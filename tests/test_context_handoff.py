import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
WATCH = ROOT / 'scripts/context-watch.py'
HANDOFF = ROOT / 'bin/conductor-handoff'
INSTALL = ROOT / 'scripts/install-context-hook.py'

FAKE_T3 = '''#!/usr/bin/env python3
import json, os, sys
stdin = sys.stdin.read() if '-' in sys.argv[1:] else ''
open(os.environ['T3_LOG'], 'a').write(json.dumps({'argv': sys.argv[1:], 'stdin': stdin}) + '\\n')
cmd = sys.argv[1:3]
mode = os.environ.get('T3_MODE', '')
if cmd == ['project', 'add']:
    if mode == 'exists':
        sys.stderr.write("ERROR: ProjectAlreadyExistsError: An active project already exists\\n    at x (y)\\n"); sys.exit(1)
elif cmd == ['thread', 'start']:
    if mode == 'lost':
        sys.stderr.write('connection reset\\n'); sys.exit(1)
    print(json.dumps({'threadId': 'mcp:new', 'runId': 'run:1', 'status': 'running', 'reply': None, 'error': None}))
elif cmd == ['thread', 'show']:
    tid = sys.argv[3]
    title = 'Old conductor run' if tid == 'thr-old' else 'x'
    runs = 0 if tid in os.environ.get('T3_EMPTY', '').split(',') and not os.path.exists(os.environ['T3_LOG'] + '.sent') else 1
    print(json.dumps({'thread': {'threadId': tid, 'title': title, 'archived': False, 'runCount': runs,
                                 'latestRunId': 'run:1' if runs else None,
                                 'link': 'https://app.t3.codes/threads/env/' + tid}, 'messages': []}))
elif cmd == ['thread', 'send']:
    open(os.environ['T3_LOG'] + '.sent', 'w').write(stdin)
elif cmd == ['thread', 'list']:
    rows = [{'threadId': 'mcp:found', 'title': os.environ.get('T3_LIST_TITLE', ''), 'createdAt': '2099-01-01T00:00:00.000Z'}]
    print(json.dumps(rows if os.environ.get('T3_LIST_TITLE') else []))
'''

FAKE_ORCA = '''#!/usr/bin/env python3
import json, os, sys
open(os.environ['ORCA_LOG'], 'a').write(json.dumps(sys.argv[1:]) + '\\n')
cmd = sys.argv[1:3]
if cmd == ['status', '--json']:
    r = {'runtime': {'state': os.environ.get('ORCA_STATE', 'ready')}}
elif cmd == ['terminal', 'create']:
    if os.environ.get('ORCA_SLOW'):
        import time; time.sleep(1)
    r = {'terminal': {'handle': 'term_new'}}
elif cmd == ['terminal', 'show']:
    if os.environ.get('ORCA_SHOW_FAIL'):
        print(json.dumps({'ok': False, 'error': {'code': 'timeout'}}))
        sys.exit(1)
    handle = sys.argv[sys.argv.index('--terminal') + 1]
    path = os.environ.get('ORCA_NEW_WT') if handle == 'term_new' and os.environ.get('ORCA_NEW_WT') else \
        os.environ.get('ORCA_OLD_WT', os.environ['ORCA_WT'])
    r = {'terminal': {'title': '\u25d1 #896 API v1 conductor', 'connected': True, 'worktreePath': path}}
elif cmd == ['worktree', 'list']:
    if os.environ.get('ORCA_LIST_FAIL_FROM'):
        n_path = os.environ['ORCA_LOG'] + '.lists'
        n = int(open(n_path).read()) + 1 if os.path.exists(n_path) else 1
        open(n_path, 'w').write(str(n))
        if n >= int(os.environ['ORCA_LIST_FAIL_FROM']):
            print(json.dumps({'ok': False, 'error': {'code': 'timeout'}}))
            sys.exit(1)
    rows = [{'path': os.environ['ORCA_HOST'], 'displayName': 'Landing Page'}] if os.environ.get('ORCA_HOST') else []
    if not os.environ.get('ORCA_UNLISTED'):
        rows.append({'path': os.environ['ORCA_WT'], 'displayName': 'API v1 #896'})
    r = {'worktrees': rows, 'truncated': bool(os.environ.get('ORCA_TRUNCATED'))}
elif cmd == ['terminal', 'send']:
    mode = open(os.environ['ORCA_SEND']).read().strip() if os.path.exists(os.environ.get('ORCA_SEND', '')) else 'ok'
    if mode == 'reject':
        print(json.dumps({'ok': True, 'result': {'send': {'accepted': False}}}))
        sys.exit(1)
    if mode == 'lost':
        print(json.dumps({'ok': False, 'error': {'code': 'transport', 'data': {'orchestrationRequestId': 'req-lost'}}}))
        sys.exit(1)
    stages = ['input_accepted'] + (['turn_started'] if mode == 'ok' else [])
    r = {'send': {'accepted': True, 'prompt': {'requestId': 'req1', 'stages': stages}}}
else:
    r = {}
print(json.dumps({'ok': True, 'result': r}))
'''


def assistant(tokens, model='claude-opus-5-5', sidechain=False):  # historical-opus
    return {'type': 'assistant', 'isSidechain': sidechain, 'message': {'model': model, 'usage': {
        'input_tokens': 10, 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': tokens - 10}}}


def launch(tid, kind='agent', ts='2099-01-01T00:00:00.000Z'):
    r = ({'isAsync': True, 'status': 'async_launched', 'agentId': tid} if kind == 'agent' else
         {'status': 'async_launched', 'taskId': tid, 'taskType': 'local_workflow'} if kind == 'workflow' else
         {'stdout': '', 'backgroundTaskId': tid})
    return {'type': 'user', 'timestamp': ts, 'message': {'content': [{'type': 'tool_result', 'content': 'launched'}]},
            'toolUseResult': r}


def notify(tid, status='completed'):
    return {'type': 'user', 'message': {'content': f'<task-notification>\n<task-id>{tid}</task-id>\n'
            f'<output-file>/tmp/{tid}.output</output-file>\n<status>{status}</status>\n'
            '<summary>done</summary>\n</task-notification>'}}


class WatchBase(unittest.TestCase):
    mode = None  # CONDUCTOR_CONTEXT_MODE for run_hook; None leaves it unset (the default, compact)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.state = self.dir / 'state'
        self.transcript = self.dir / 's1.jsonl'
        self.cwd = self.dir / 'repo'
        self.cwd.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, *rows, skill='conductor'):
        lines = []
        if skill:
            lines.append({'type': 'user', 'message': {'content': [{'type': 'text', 'text':
                          f'Base directory for this skill: /home/x/dev/conductor-plugin/skills/{skill}\n\n# Conductor'}]}})
        lines += rows
        self.transcript.write_text(''.join(json.dumps(r) + '\n' for r in lines))

    def run_hook(self, event='PostToolUse', env_extra=None, **extra):
        payload = {'hook_event_name': event, 'session_id': 's1', 'transcript_path': str(self.transcript),
                   'cwd': str(self.cwd), 'permission_mode': 'bypassPermissions', **extra}
        env = dict(os.environ, XDG_STATE_HOME=str(self.state))
        for k in ('CONDUCTOR_CONTEXT_WATCH', 'CONDUCTOR_HANDOFF_PCT', 'CONDUCTOR_HANDOFF_NOW_PCT',
                  'CONDUCTOR_CONTEXT_WINDOW', 'CONDUCTOR_LANE_MAX_HOURS', 'CONDUCTOR_CONTEXT_MODE',
                  'CONDUCTOR_CHECKPOINT_PCT', 'CONDUCTOR_CHECKPOINT_NOW_PCT'):
            env.pop(k, None)
        if self.mode:
            env['CONDUCTOR_CONTEXT_MODE'] = self.mode
        env.update(env_extra or {})
        p = subprocess.run([sys.executable, str(WATCH)], input=json.dumps(payload), capture_output=True,
                           text=True, env=env)
        self.assertEqual(p.returncode, 0)
        return json.loads(p.stdout) if p.stdout.strip() else None


class ContextWatchTest(WatchBase):
    """The hand-over behaviour from before compaction in place became the default (Ivan, 18 Nov 2026)."""
    mode = 'handoff'

    def test_below_threshold_is_silent(self):
        self.write(assistant(650_000))
        self.assertIsNone(self.run_hook())

    def test_threshold_injects_once_then_stop_blocks_once(self):
        self.write(assistant(720_000), assistant(990_000, sidechain=True))
        out = self.run_hook()
        ctx = out['hookSpecificOutput']['additionalContext']
        self.assertIn('72%', ctx)
        self.assertIn('conductor-handoff', ctx)
        self.assertIsNone(self.run_hook())
        stop = self.run_hook('Stop', stop_hook_active=False)
        self.assertEqual(stop['decision'], 'block')
        self.assertIsNone(self.run_hook('Stop', stop_hook_active=True))
        self.assertIsNone(self.run_hook('Stop', stop_hook_active=False))

    def test_now_level_says_hand_off_now(self):
        self.write(assistant(720_000))
        self.run_hook()
        self.write(assistant(870_000))
        self.assertIn('Hand off now', self.run_hook()['hookSpecificOutput']['additionalContext'])

    def test_compaction_rearms_the_levels(self):
        self.write(assistant(750_000))
        self.assertIsNotNone(self.run_hook())
        self.write(assistant(120_000))
        self.assertIsNone(self.run_hook())
        self.write(assistant(710_000))
        self.assertIsNotNone(self.run_hook())

    def test_skill_path_with_spaces_is_detected(self):
        self.transcript.write_text(json.dumps({'type': 'user', 'message': {'content': [{'type': 'text', 'text':
            'Base directory for this skill: /home/x/My Plugins/skills/conductor-claude\n\n# C'}]}}) + '\n'
            + json.dumps(assistant(900_000)) + '\n')
        self.assertIsNotNone(self.run_hook())
        self.assertEqual(json.loads((self.state / 'conductor/context/s1.json').read_text())['skill'], 'conductor-claude')

    def test_subagent_and_non_conductor_sessions_are_ignored(self):
        self.write(assistant(900_000))
        self.assertIsNone(self.run_hook(agent_id='abc'))
        self.write(assistant(900_000), skill=None)
        self.state = self.dir / 'state2'
        self.assertIsNone(self.run_hook())

    def test_work_list_marks_a_conductor_session(self):
        self.write(assistant(900_000), skill=None)
        (self.cwd / '.conductor').mkdir()
        (self.cwd / '.conductor/work-list.md').write_text('- item\n')
        self.assertIsNotNone(self.run_hook())

    def test_statusline_window_overrides_model_default(self):
        self.write(assistant(150_000, model='claude-fable-5-1'))
        self.assertIsNone(self.run_hook())
        (self.state / 'conductor/context/s1.window').write_text('200000\n')
        self.assertIn('75%', self.run_hook()['hookSpecificOutput']['additionalContext'])

    def test_stop_waits_while_lanes_report_here_then_blocks_once_they_land(self):
        self.write(launch('a1'), launch('w1', 'workflow'), launch('b1', 'bash'), assistant(720_000))
        out = self.run_hook()
        self.assertIn('3 background lane(s)', out['hookSpecificOutput']['additionalContext'])
        self.assertIsNone(self.run_hook('Stop'))
        with self.transcript.open('a') as fh:
            for row in (notify('a1'), notify('w1', 'failed'), assistant(725_000)):
                fh.write(json.dumps(row) + '\n')
        self.assertIsNone(self.run_hook('Stop'))  # b1 still running
        with self.transcript.open('a') as fh:
            fh.write(json.dumps(notify('b1', 'killed')) + '\n')
        out = self.run_hook('Stop')
        self.assertEqual(out['decision'], 'block')
        self.assertNotIn('background lane', out['reason'])

    def test_a_lane_that_never_reports_stops_counting_after_the_age_limit(self):
        self.write(launch('a1', ts='2020-01-01T00:00:00.000Z'), assistant(720_000))
        self.assertEqual(self.run_hook('Stop')['decision'], 'block')

    def test_interim_status_keeps_the_lane_live(self):
        self.write(launch('a1'), notify('a1', 'blocked'), assistant(720_000))
        self.assertIsNone(self.run_hook('Stop'))

    def test_quoted_notification_in_a_launch_does_not_finish_the_lane(self):
        row = launch('a1')
        row['toolUseResult']['prompt'] = '<task-notification><task-id>a1</task-id><status>completed</status>'
        row['message']['content'][0]['content'] = '<task-id>a1</task-id> <status>completed</status>'
        self.write(row, assistant(720_000))
        self.assertIsNone(self.run_hook('Stop'))

    def test_replaced_transcript_is_read_again_and_keeps_known_lanes(self):
        self.write(launch('a1'), *[assistant(100_000)] * 40)
        self.assertIsNone(self.run_hook())
        self.write(launch('b1', 'bash'), *[assistant(100_000)] * 40, notify('a1'), assistant(720_000))
        self.assertIsNone(self.run_hook('Stop'))  # b1 sits at the start of the replacement
        self.write(notify('b1'), assistant(720_000))  # shorter replacement; a1 was finished above
        self.assertEqual(self.run_hook('Stop')['decision'], 'block')

    def test_sidechain_launches_are_not_this_sessions_lanes(self):
        row = launch('a1')
        row['isSidechain'] = True
        self.write(row, assistant(720_000))
        self.assertEqual(self.run_hook('Stop')['decision'], 'block')

    def test_recorded_handoff_silences_the_watch(self):
        self.write(assistant(900_000))
        self.run_hook()
        (self.state / 'conductor/context/s1.handoff.json').write_text(json.dumps({'status': 'done'}))
        self.assertIsNone(self.run_hook('Stop', stop_hook_active=False))


class CompactModeTest(WatchBase):
    """The default: the session compacts in place and carries on (Ivan, 18 Nov 2026)."""

    def ctx(self, out):
        return out['hookSpecificOutput']['additionalContext']

    def test_default_mode_is_compact_and_says_not_to_hand_over(self):
        self.write(assistant(720_000))
        ctx = self.ctx(self.run_hook())
        self.assertIn('72% of its context window (720,000 of 1,000,000 tokens)', ctx)
        self.assertIn('compact it automatically soon', ctx)
        self.assertIn('same session', ctx)
        self.assertIn('Do NOT write a continuation order, do NOT run conductor-handoff', ctx)
        self.assertIn('do NOT start a successor', ctx)
        self.assertIn('your work-list or TASKS file', ctx)
        self.assertIn('carry on with the work', ctx)
        self.assertNotIn('Hand off now', ctx)

    def test_unknown_mode_means_compact(self):
        self.mode = 'sideways'
        self.write(assistant(720_000))
        self.assertIn('Do NOT write a continuation order', self.ctx(self.run_hook()))

    def test_checkpoint_is_said_once_per_level(self):
        self.write(assistant(720_000))
        self.assertIsNotNone(self.run_hook())
        self.assertIsNone(self.run_hook())
        self.write(assistant(870_000))
        self.assertIn('87%', self.ctx(self.run_hook()))
        self.assertIsNone(self.run_hook())

    def test_checkpoint_names_the_work_list_and_the_live_lanes(self):
        (self.cwd / '.conductor').mkdir()
        (self.cwd / '.conductor/work-list.md').write_text('- item\n')
        self.write(launch('a1'), launch('b1', 'bash'), assistant(720_000))
        ctx = self.ctx(self.run_hook())
        self.assertIn(str(self.cwd / '.conductor/work-list.md'), ctx)
        self.assertIn('a1, b1', ctx)

    def test_stop_is_never_blocked(self):
        self.write(assistant(900_000))
        self.assertIsNone(self.run_hook('Stop', stop_hook_active=False))
        self.assertIsNone(self.run_hook('Stop', stop_hook_active=False))
        self.assertIsNotNone(self.run_hook())  # the Stop did not use up the level's checkpoint

    def test_checkpoint_aliases_win_over_the_handoff_names(self):
        self.write(assistant(420_000))
        env = {'CONDUCTOR_HANDOFF_PCT': '90', 'CONDUCTOR_HANDOFF_NOW_PCT': '95', 'CONDUCTOR_CHECKPOINT_PCT': '40'}
        self.assertIn('42%', self.ctx(self.run_hook(env_extra=env)))

    def test_bench_handoff_settings_still_set_the_levels(self):
        self.write(assistant(410_000))
        env = {'CONDUCTOR_HANDOFF_PCT': '40', 'CONDUCTOR_HANDOFF_NOW_PCT': '45'}
        self.assertIsNotNone(self.run_hook(env_extra=env))
        self.write(assistant(460_000))
        self.assertIsNotNone(self.run_hook(env_extra=env))

    def test_session_start_after_compaction_says_reread_once(self):
        (self.cwd / '.conductor').mkdir()
        (self.cwd / '.conductor/work-list.md').write_text('- item\n')
        self.write(launch('a1'), assistant(750_000))
        self.assertIsNotNone(self.run_hook())
        out = self.run_hook('SessionStart', source='compact')
        self.assertEqual(out['hookSpecificOutput']['hookEventName'], 'SessionStart')
        ctx = self.ctx(out)
        self.assertIn('just compacted', ctx)
        self.assertIn('Before any other action, re-read', ctx)
        self.assertIn(str(self.cwd / '.conductor/work-list.md'), ctx)
        self.assertIn("the run's order", ctx)
        self.assertIn('task ids', ctx)
        self.assertIn('a1', ctx)
        self.assertIn('Do not redo a step the work-list marks done', ctx)
        self.assertIn('unchanged', ctx)
        with self.transcript.open('a') as fh:
            fh.write(json.dumps(assistant(120_000)) + '\n')
        self.assertIsNone(self.run_hook())  # the re-read was said once, at the session start
        with self.transcript.open('a') as fh:
            fh.write(json.dumps(assistant(710_000)) + '\n')
        self.assertIn('Do NOT write a continuation order', self.ctx(self.run_hook()))  # the levels count again

    def test_a_confirmed_compaction_rearms_the_levels_whatever_the_drop(self):
        # Review of 18 Nov 2026: only a 20-point drop re-armed the levels, so a compaction that freed less left them
        # used up and the next fill got no checkpoint.
        env = {'CONDUCTOR_HANDOFF_PCT': '40', 'CONDUCTOR_HANDOFF_NOW_PCT': '45'}

        def at(tokens):
            with self.transcript.open('a') as fh:
                fh.write(json.dumps(assistant(tokens)) + '\n')
            return self.run_hook(env_extra=env)

        self.write(assistant(410_000))
        self.assertIn('Do NOT write a continuation order', self.ctx(self.run_hook(env_extra=env)))
        self.assertIn('Do NOT write a continuation order', self.ctx(at(460_000)))
        self.assertIn('just compacted', self.ctx(self.run_hook('SessionStart', env_extra=env, source='compact')))
        self.assertIsNone(at(300_000))  # a 16-point drop: no second re-read, and nothing to checkpoint yet
        self.assertIn('Do NOT write a continuation order', self.ctx(at(410_000)))
        self.assertIn('Do NOT write a continuation order', self.ctx(at(460_000)))
        self.assertIsNone(at(465_000))  # once per level

    def test_ordinary_session_starts_say_nothing(self):
        self.write(assistant(750_000))
        for source in ('startup', 'resume', 'clear', 'fork', None):
            self.assertIsNone(self.run_hook('SessionStart', source=source), source)
        self.assertIsNotNone(self.run_hook())  # and they did not use up the checkpoint

    def test_session_start_outside_a_conductor_session_says_nothing(self):
        self.write(assistant(750_000), skill=None)
        self.assertIsNone(self.run_hook('SessionStart', source='compact'))

    def test_without_the_session_start_hook_the_first_tool_call_after_compaction_says_it(self):
        self.write(assistant(750_000))
        self.assertIsNotNone(self.run_hook())
        self.write(assistant(120_000))
        self.assertIn('just compacted', self.ctx(self.run_hook()))
        self.assertIsNone(self.run_hook())

    def test_a_stop_first_after_compaction_keeps_the_reread_for_the_next_tool_call(self):
        self.write(assistant(750_000))
        self.run_hook()
        self.write(assistant(120_000))
        self.assertIsNone(self.run_hook('Stop'))
        self.assertIn('just compacted', self.ctx(self.run_hook()))

    def test_handoff_mode_adds_nothing_at_session_start(self):
        self.mode = 'handoff'
        self.write(assistant(750_000))
        self.assertIsNone(self.run_hook('SessionStart', source='compact'))


class HandoffTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.wt = self.dir / 'wt'
        (self.wt / '.conductor/work-orders').mkdir(parents=True)
        subprocess.run(['git', 'init', '-q', str(self.wt)], check=True)
        self.order = self.wt / '.conductor/work-orders/run-continue.md'
        self.order.write_text('# Continue\n' + 'state line\n' * 60)
        self.bin = self.dir / 'bin'
        self.bin.mkdir()
        (self.bin / 'orca').write_text(FAKE_ORCA)
        (self.bin / 'orca').chmod(0o755)
        # The real t3 must never be reached from a test: a run inside T3 Code once started a real thread here.
        (self.bin / 't3').write_text('#!/bin/sh\necho "test used the t3 stand-in without t3_env()" >&2\nexit 99\n')
        (self.bin / 't3').chmod(0o755)
        self.log = self.dir / 'orca.log'
        self.state = self.dir / 'state'
        sd = self.state / 'conductor/context'
        sd.mkdir(parents=True)
        (sd / 's1.json').write_text(json.dumps({'skill': 'conductor-claude', 'model': 'claude-opus-5-5',  # historical-opus
                                                'permission_mode': 'bypassPermissions', 'pct': 72}))

    def tearDown(self):
        self.tmp.cleanup()

    def run_handoff(self, *args, **env_extra):
        env = dict(os.environ, PATH=f'{self.bin}:{os.environ["PATH"]}', ORCA_LOG=str(self.log),
                   ORCA_SEND=str(self.dir / 'send-mode'),
                   XDG_STATE_HOME=str(self.state), CLAUDE_CODE_SESSION_ID='s1', CLAUDE_EFFORT='high',
                   ORCA_TERMINAL_HANDLE='term_old', ORCA_WT=str(self.wt.resolve()))
        env.pop('T3CODE_THREAD_ID', None)  # a test run from inside T3 Code must not switch these tests to T3
        env['CONDUCTOR_T3'] = str(self.bin / 't3')  # never an inherited override (review round 1 of #45)
        env.update(env_extra)
        return subprocess.run([sys.executable, str(HANDOFF), '--order', str(self.order), *args],
                              capture_output=True, text=True, env=env, cwd=self.wt)

    def calls(self):
        return [json.loads(l) for l in self.log.read_text().splitlines()] if self.log.exists() else []

    def t3_env(self, **extra):
        (self.bin / 't3').write_text(FAKE_T3)
        (self.bin / 't3').chmod(0o755)
        self.t3_log = self.dir / 't3.log'
        return dict(T3CODE_THREAD_ID='thr-old', T3_LOG=str(self.t3_log), ORCA_TERMINAL_HANDLE='', **extra)

    def t3_calls(self):
        return [json.loads(l) for l in self.t3_log.read_text().splitlines()] if self.t3_log.exists() else []

    def test_in_t3_the_successor_is_a_t3_thread(self):
        p = self.run_handoff(**self.t3_env())
        self.assertEqual(p.returncode, 0, p.stderr)
        calls = self.t3_calls()
        self.assertEqual(calls[0]['argv'][:3], ['thread', 'show', 'thr-old'])  # the title comes from this thread
        add = next(c['argv'] for c in calls if c['argv'][:2] == ['project', 'add'])
        self.assertEqual(add[2], str(self.wt.resolve()))
        start = next(c for c in calls if c['argv'][:2] == ['thread', 'start'])
        argv = start['argv']
        self.assertEqual(argv[2:4], [str(self.wt.resolve()), '-'])
        self.assertEqual(argv[argv.index('--model') + 1], 'claude-opus-5-6')
        self.assertEqual(argv[argv.index('--provider') + 1], 'claudeAgent')
        self.assertEqual(argv[argv.index('--title') + 1], 'Old conductor run (cont.)')
        self.assertTrue(start['stdin'].startswith('/conductor-claude Read '))
        self.assertIn('(T3 thread thr-old)', start['stdin'])
        self.assertIn('cd there before anything else', start['stdin'])
        self.assertFalse(self.calls())  # Orca is never called
        self.assertIn('T3 sidebar', p.stdout)
        self.assertIn('t3 thread send mcp:new', p.stdout)
        marker = json.loads((self.state / 'conductor/context/s1.handoff.json').read_text())
        self.assertEqual((marker['status'], marker['via'], marker['to_thread']), ('done', 't3', 'mcp:new'))
        rows = [json.loads(l) for l in (self.wt / '.conductor/handoffs.jsonl').read_text().splitlines()]
        self.assertEqual([r['status'] for r in rows], ['created', 'done'])
        again = self.run_handoff(**self.t3_env())
        self.assertEqual(again.returncode, 4)  # already handed off

    def test_existing_t3_project_is_fine(self):
        p = self.run_handoff(**self.t3_env(T3_MODE='exists'))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(any(c['argv'][:2] == ['thread', 'start'] for c in self.t3_calls()))

    def test_lost_t3_start_is_found_by_title_and_never_started_twice(self):
        p = self.run_handoff(**self.t3_env(T3_MODE='lost'))
        self.assertEqual(p.returncode, 5)
        self.assertIn('cannot start a second one', p.stderr)
        p2 = self.run_handoff(**self.t3_env(T3_LIST_TITLE='Old conductor run (cont.)'))
        self.assertEqual(p2.returncode, 0, p2.stderr)
        self.assertEqual(sum(c['argv'][:2] == ['thread', 'start'] for c in self.t3_calls()), 1)
        self.assertIn('mcp:found', p2.stdout)

    def test_recovered_empty_thread_gets_the_prompt_before_it_counts(self):
        self.run_handoff(**self.t3_env(T3_MODE='lost'))
        p = self.run_handoff(**self.t3_env(T3_LIST_TITLE='Old conductor run (cont.)', T3_EMPTY='mcp:found'))
        self.assertEqual(p.returncode, 0, p.stderr)
        send = next(c for c in self.t3_calls() if c['argv'][:2] == ['thread', 'send'])
        self.assertEqual(send['argv'][2:4], ['mcp:found', '-'])
        self.assertTrue(send['stdin'].startswith('/conductor-claude Read '))
        self.assertEqual(sum(c['argv'][:2] == ['thread', 'start'] for c in self.t3_calls()), 1)

    def test_switching_transport_while_a_t3_start_is_pending_is_refused(self):
        self.run_handoff(**self.t3_env(T3_MODE='lost'))
        p = self.run_handoff('--via', 'orca', **dict(self.t3_env(T3_LIST_TITLE='Old conductor run (cont.)'),
                                                     ORCA_TERMINAL_HANDLE='term_old'))
        self.assertEqual(p.returncode, 5)
        self.assertIn('--via t3 to finish it', p.stderr)
        self.assertFalse(any(c[:2] == ['terminal', 'create'] for c in self.calls()))

    def test_inherited_conductor_t3_is_not_used(self):
        outside = self.dir / 'outside-t3'
        outside.write_text('#!/bin/sh\necho ran > "$0.ran"\nexit 1\n')
        outside.chmod(0o755)
        os.environ['CONDUCTOR_T3'] = str(outside)
        try:
            p = self.run_handoff(**self.t3_env())
        finally:
            del os.environ['CONDUCTOR_T3']
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertFalse((self.dir / 'outside-t3.ran').exists())

    def test_lost_t3_start_with_no_thread_found_stops(self):
        self.run_handoff(**self.t3_env(T3_MODE='lost'))
        p = self.run_handoff(**self.t3_env())
        self.assertEqual(p.returncode, 5)
        self.assertIn('Look in the T3 sidebar', p.stderr)
        self.assertEqual(sum(c['argv'][:2] == ['thread', 'start'] for c in self.t3_calls()), 1)

    def test_via_orca_overrides_t3_detection(self):
        p = self.run_handoff('--via', 'orca', **dict(self.t3_env(), ORCA_TERMINAL_HANDLE='term_old'))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(any(c[:2] == ['terminal', 'create'] for c in self.calls()))
        self.assertFalse(any(c['argv'][:2] == ['thread', 'start'] for c in self.t3_calls()))

    def test_hands_off_with_this_sessions_settings(self):
        p = self.run_handoff()
        self.assertEqual(p.returncode, 0, p.stderr)
        calls = self.calls()
        create = next(c for c in calls if c[:2] == ['terminal', 'create'])
        launch = create[create.index('--command') + 1]
        self.assertIn('claude --model claude-opus-5-6 --effort high --dangerously-skip-permissions', launch)
        self.assertEqual(create[create.index('--title') + 1], '#896 API v1 conductor (cont.)')
        send = next(c for c in calls if c[:2] == ['terminal', 'send'])
        prompt = send[send.index('--text') + 1]
        self.assertTrue(prompt.startswith(f'/conductor-claude Read {self.order.resolve()}'))
        self.assertIn('72% context', prompt)
        rename = next(c for c in calls if c[:2] == ['terminal', 'rename'])
        self.assertEqual(rename[rename.index('--title') + 1], '#896 API v1 conductor (handed off)')
        rows = [json.loads(l) for l in (self.wt / '.conductor/handoffs.jsonl').read_text().splitlines()]
        self.assertEqual([(r['status'], r['to_terminal']) for r in rows], [('created', 'term_new'), ('done', 'term_new')])
        marker = json.loads((self.state / 'conductor/context/s1.handoff.json').read_text())
        self.assertEqual((marker['status'], marker['to_terminal']), ('done', 'term_new'))
        self.assertEqual(self.run_handoff().returncode, 4)  # already handed off

    def test_output_names_the_sidebar_workspace_and_tab(self):
        p = self.run_handoff()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('Orca sidebar: workspace "API v1 #896", tab "#896 API v1 conductor (cont.)"', p.stdout)

    def test_unlisted_worktree_with_no_listed_host_is_refused_before_any_terminal(self):
        p = self.run_handoff(ORCA_UNLISTED='1')
        self.assertEqual(p.returncode, 6, p.stderr)
        self.assertIn('does not list', p.stderr)
        self.assertFalse([c for c in self.calls() if c[:2] == ['terminal', 'create']])
        self.assertFalse((self.wt / '.conductor/handoffs.jsonl').exists())

    def test_unlisted_target_opens_its_tab_in_the_old_sessions_listed_worktree(self):
        host = str((self.dir / 'host').resolve())
        p = self.run_handoff(ORCA_UNLISTED='1', ORCA_HOST=host, ORCA_OLD_WT=host)
        self.assertEqual(p.returncode, 0, p.stderr)
        create = next(c for c in self.calls() if c[:2] == ['terminal', 'create'])
        self.assertEqual(create[create.index('--worktree') + 1], f'path:{host}')
        self.assertIn(f'cd {self.wt.resolve()} && claude', create[create.index('--command') + 1])
        self.assertIn('workspace "Landing Page"', p.stdout)
        self.assertIn(f'the session works in {self.wt.resolve()}', p.stdout)

    def test_terminal_worktree_overrides_the_host(self):
        host = str((self.dir / 'other').resolve())
        p = self.run_handoff('--terminal-worktree', host, ORCA_UNLISTED='1', ORCA_HOST=host)
        self.assertEqual(p.returncode, 0, p.stderr)
        create = next(c for c in self.calls() if c[:2] == ['terminal', 'create'])
        self.assertEqual(create[create.index('--worktree') + 1], f'path:{host}')

    def test_failed_host_lookup_is_not_taken_as_visible(self):
        host = str((self.dir / 'host').resolve())
        p = self.run_handoff(ORCA_UNLISTED='1', ORCA_HOST=host, ORCA_OLD_WT=host, ORCA_LIST_FAIL_FROM='2')
        self.assertEqual(p.returncode, 5, p.stderr)
        self.assertFalse([c for c in self.calls() if c[:2] == ['terminal', 'create']])

    def test_truncated_worktree_list_is_a_failed_read(self):
        p = self.run_handoff(ORCA_TRUNCATED='1')
        self.assertEqual(p.returncode, 5, p.stderr)
        self.assertIn('truncated', p.stderr)
        self.assertFalse([c for c in self.calls() if c[:2] == ['terminal', 'create']])

    def _seed_pending(self):
        sd = self.state / 'conductor/context'
        (sd / 's1.handoff.json').write_text(json.dumps({'status': 'pending', 'to_terminal': 'term_new',
                                                         'prompt': 'p', 'attempts': 1}))

    def test_pending_terminal_in_an_unlisted_worktree_is_not_sent_to(self):
        self._seed_pending()
        host = str((self.dir / 'host').resolve())
        p = self.run_handoff(ORCA_UNLISTED='1', ORCA_HOST=host, ORCA_OLD_WT=host, ORCA_NEW_WT=str(self.wt.resolve()))
        self.assertEqual(p.returncode, 6, p.stderr)
        self.assertIn('pending successor terminal term_new', p.stderr)
        self.assertFalse([c for c in self.calls() if c[:2] in (['terminal', 'send'], ['terminal', 'create'])])

    def test_pending_terminal_in_a_listed_worktree_is_reused_and_named(self):
        self._seed_pending()
        host = str((self.dir / 'host').resolve())
        p = self.run_handoff(ORCA_UNLISTED='1', ORCA_HOST=host, ORCA_OLD_WT=host, ORCA_NEW_WT=host)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertFalse([c for c in self.calls() if c[:2] == ['terminal', 'create']])
        self.assertIn('workspace "Landing Page"', p.stdout)

    def test_allow_unlisted_hands_off_and_says_it_is_hidden(self):
        p = self.run_handoff('--allow-unlisted', ORCA_UNLISTED='1')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('NOT in the Orca sidebar', p.stdout)
        self.assertIn('orca terminal read --terminal term_new', p.stdout)

    def test_failed_send_is_not_a_handoff_and_a_rerun_reuses_the_terminal(self):
        (self.dir / 'send-mode').write_text('reject')
        self.assertEqual(self.run_handoff().returncode, 5)
        marker = json.loads((self.state / 'conductor/context/s1.handoff.json').read_text())
        self.assertEqual(marker['status'], 'pending')
        (self.dir / 'send-mode').write_text('noturn')
        self.assertEqual(self.run_handoff().returncode, 5)
        (self.dir / 'send-mode').write_text('ok')
        self.assertEqual(self.run_handoff().returncode, 0)
        calls = self.calls()
        self.assertEqual(sum(c[:2] == ['terminal', 'create'] for c in calls), 1)
        sends = [c for c in calls if c[:2] == ['terminal', 'send']]
        self.assertNotIn('--retry-request', sends[0])
        self.assertEqual(sends[-1][sends[-1].index('--retry-request') + 1], 'req1')

    def test_concurrent_handoffs_start_one_successor(self):
        env = dict(os.environ, PATH=f'{self.bin}:{os.environ["PATH"]}', ORCA_LOG=str(self.log), ORCA_SLOW='1',
                   XDG_STATE_HOME=str(self.state), CLAUDE_CODE_SESSION_ID='s1', ORCA_TERMINAL_HANDLE='term_old',
                   ORCA_WT=str(self.wt.resolve()))
        env.pop('T3CODE_THREAD_ID', None)
        env['CONDUCTOR_T3'] = str(self.bin / 't3')
        procs = [subprocess.Popen([sys.executable, str(HANDOFF), '--order', str(self.order)], env=env, cwd=self.wt,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for _ in range(2)]
        self.assertEqual(sorted(p.wait() for p in procs), [0, 4])
        self.assertEqual(sum(c[:2] == ['terminal', 'create'] for c in self.calls()), 1)

    def test_lost_response_retries_the_same_request_and_prompt(self):
        (self.dir / 'send-mode').write_text('lost')
        self.assertEqual(self.run_handoff().returncode, 5)
        state = self.state / 'conductor/context/s1.json'
        state.write_text(json.dumps(dict(json.loads(state.read_text()), pct=73)))
        (self.dir / 'send-mode').write_text('ok')
        self.assertEqual(self.run_handoff().returncode, 0)
        sends = [c for c in self.calls() if c[:2] == ['terminal', 'send']]
        self.assertEqual(sends[1][sends[1].index('--retry-request') + 1], 'req-lost')
        self.assertEqual(sends[0][sends[0].index('--text') + 1], sends[1][sends[1].index('--text') + 1])

    def test_unconfirmed_pending_terminal_blocks_a_new_one(self):
        (self.dir / 'send-mode').write_text('noturn')
        self.assertEqual(self.run_handoff().returncode, 5)
        self.assertEqual(self.run_handoff(ORCA_SHOW_FAIL='1').returncode, 5)
        self.assertEqual(sum(c[:2] == ['terminal', 'create'] for c in self.calls()), 1)

    def test_pending_check_survives_a_missing_orca(self):
        (self.dir / 'send-mode').write_text('noturn')
        self.assertEqual(self.run_handoff().returncode, 5)
        (self.bin / 'orca').write_text('#!/bin/sh\necho not json\nexit 1\n')
        p = self.run_handoff()
        self.assertEqual(p.returncode, 5, p.stderr)
        self.assertNotIn('Traceback', p.stderr)

    def test_successor_skips_permissions_whatever_this_session_was_in(self):
        sd = self.state / 'conductor/context/s1.json'
        for mode in ('plan', 'default', None):
            sd.write_text(json.dumps({'skill': 'conductor', 'model': 'claude-opus-5-5', 'pct': 72,  # historical-opus
                                      **({'permission_mode': mode} if mode else {})}))
            p = self.run_handoff('--dry-run')
            self.assertIn('--dangerously-skip-permissions', json.loads(p.stdout)['launch'], mode)
        sd.unlink()
        p = self.run_handoff('--dry-run')
        self.assertIn('--dangerously-skip-permissions', json.loads(p.stdout)['launch'])

    def test_successor_effort_is_high_whatever_the_ambient_effort(self):
        p = self.run_handoff('--dry-run', CLAUDE_EFFORT='medium')
        self.assertIn('--effort high', json.loads(p.stdout)['launch'])

    def test_explicit_effort_still_wins(self):
        p = self.run_handoff('--effort', 'xhigh', '--dry-run', CLAUDE_EFFORT='medium')
        self.assertIn('--effort xhigh', json.loads(p.stdout)['launch'])

    def test_fable_session_hands_off_to_fable_with_opus_fallback(self):
        (self.state / 'conductor/context/s1.json').write_text(json.dumps(
            {'skill': 'conductor', 'model': 'claude-fable-5-2', 'pct': 72}))
        launch = json.loads(self.run_handoff('--dry-run').stdout)['launch']
        self.assertIn('claude --model fable --fallback-model claude-opus-5-6 --effort high', launch)

    def test_every_permission_mode_is_explicit(self):
        for mode, flag in (('manual', '--permission-mode manual'), ('default', '--permission-mode default')):
            p = self.run_handoff('--permission-mode', mode, '--dry-run')
            self.assertIn(flag, json.loads(p.stdout)['launch'])

    def test_short_order_is_refused(self):
        self.order.write_text('todo\n')
        self.assertEqual(self.run_handoff().returncode, 2)
        self.assertEqual(self.calls(), [])

    def test_orca_not_ready_prints_the_manual_command(self):
        p = self.run_handoff(ORCA_STATE='starting')
        self.assertEqual(p.returncode, 3)
        self.assertIn('claude --model claude-opus-5-6', p.stderr)
        self.assertFalse(any(c[:2] == ['terminal', 'create'] for c in self.calls()))

    def test_chain_guard(self):
        import time
        rows = [json.dumps({'epoch': int(time.time()) - 60 * i}) for i in range(3)]
        (self.wt / '.conductor/handoffs.jsonl').write_text('\n'.join(rows) + '\n')
        self.assertEqual(self.run_handoff().returncode, 4)
        self.assertEqual(self.run_handoff('--force').returncode, 0)


class InstallTest(unittest.TestCase):
    def test_install_is_idempotent_and_keeps_other_hooks(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / 'claude'
            cfg.mkdir()
            other = {'matcher': '*', 'hooks': [{'type': 'command', 'command': 'orca-hook'},
                                               {'type': 'command', 'command': 'python3 /opt/co/context-watch.py --audit'}]}
            (cfg / 'settings.json').write_text(json.dumps({'model': 'opus', 'hooks': {'PostToolUse': [other]}}))
            env = dict(os.environ, CLAUDE_CONFIG_DIR=str(cfg))
            run = lambda *a: subprocess.run([sys.executable, str(INSTALL), '--bin-dir', str(Path(tmp) / 'bin'), *a],
                                            capture_output=True, text=True, env=env)
            self.assertEqual(run().returncode, 0)
            first = (cfg / 'settings.json').read_text()
            self.assertEqual(run().returncode, 0)
            self.assertEqual(first, (cfg / 'settings.json').read_text())
            s = json.loads(first)
            self.assertEqual(s['hooks']['PostToolUse'][0], other)
            self.assertIn('context-watch.py', s['hooks']['PostToolUse'][1]['hooks'][0]['command'])
            self.assertIn('context-watch.py', s['hooks']['Stop'][0]['hooks'][0]['command'])
            self.assertEqual(len(s['hooks']['SessionStart']), 1)  # registered once after two runs
            self.assertEqual(s['hooks']['SessionStart'][0]['matcher'], 'compact')
            self.assertIn('conductor-context-watch', s['hooks']['SessionStart'][0]['hooks'][0]['command'])
            self.assertTrue((Path(tmp) / 'bin/conductor-handoff').is_symlink())
            self.assertEqual(run('--uninstall').returncode, 0)
            s = json.loads((cfg / 'settings.json').read_text())
            self.assertEqual(s['hooks'], {'PostToolUse': [other]})
            self.assertFalse((Path(tmp) / 'bin/conductor-handoff').exists())

    def test_plugin_hooks_register_the_compaction_reread(self):
        hooks = json.loads((ROOT / 'hooks/hooks.json').read_text())['hooks']
        self.assertEqual(sorted(hooks), ['PostToolUse', 'SessionStart', 'Stop'])
        self.assertEqual([g['matcher'] for g in hooks['SessionStart']], ['compact'])
        self.assertIn('context-watch.py', hooks['SessionStart'][0]['hooks'][0]['command'])

    def test_install_creates_a_missing_settings_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / 'fresh/config/settings.json'
            p = subprocess.run([sys.executable, str(INSTALL), '--settings', str(target), '--no-link'],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn('conductor-context-watch', target.read_text())

    def test_copy_install_hooks_only_the_prefix_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            home, prefix = Path(tmp) / 'home', Path(tmp) / 'claude config'
            (home / '.claude').mkdir(parents=True)
            env = dict(os.environ, HOME=str(home))
            env.pop('CLAUDE_CONFIG_DIR', None)
            subprocess.run(['bash', str(ROOT / 'install.sh'), '--prefix', str(prefix), '--bin', str(Path(tmp) / 'bin')],
                           check=True, capture_output=True, text=True, env=env)
            s = json.loads((prefix / 'settings.json').read_text())
            self.assertIn(str(prefix / 'conductor/context-watch.py'), s['hooks']['Stop'][0]['hooks'][0]['command'])
            self.assertFalse((home / '.claude/settings.json').exists())
            stop = s['hooks']['Stop'][0]['hooks'][0]['command']
            p = subprocess.run(['bash', '-c', stop], input=json.dumps({'hook_event_name': 'Stop'}),
                               capture_output=True, text=True, env=env)
            self.assertEqual((p.returncode, p.stderr), (0, ''))


if __name__ == '__main__':
    unittest.main()
