"""Conductor routing and structure (IvanOboth/conductor-plugin#59; Ivan, 20 Nov 2026).

Astra leads Codex runs, Neon takes independent implementation and runtime checks and Fable pairs with
Astra for ambitious visual design. Historical routing evidence stays in references/routing-history.md.
The Conductor skill was cut from 116.7 KB
to one routing section plus cold `references/` files, so it must stay small and every reference it links must exist.
The browser-evidence marker block stays in SKILL.md: bench-factory's tools/browser-evidence/install.py copies it.
"""
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/conductor/SKILL.md'
HISTORY_FILE = 'skills/conductor/references/routing-history.md'
MAX_SKILL_BYTES = 65_000

OLD_SOL = re.compile(r'gpt-6\.1-sol|GPT-6\.1 Sol')
OLD_OPUS = re.compile(r'Opus 5\.5|opus-5\.5|claude-opus-5-5|claude-opus-5\.5')
# Wording that prescribes a model for a lane: an invocation, a table model cell or a role/effort clause.
PRESCRIBES_OLD_SOL = [
    re.compile(r'-m\s+gpt-6\.1-sol'),
    re.compile(r'gpt-6\.1-sol\s+(--effort|-c\s+model_reasoning_effort)'),
    re.compile(r'model[\'"]?\s*[:=]\s*[\'"]?gpt-6\.1-sol'),
    re.compile(r'\|\s*`?gpt-6\.1-sol`?\s*\|'),
    re.compile(r'GPT-6\.1 Sol,? (at )?\(?`(high|xhigh|max)`\)?(?! scored)'),
    re.compile(r'GPT-6\.1 Sol (is the only GPT model|takes|reviews|owns|runs)'),
]
PRESCRIBES_OLD_OPUS = [
    re.compile(r'-m\s+claude-opus-5[.-]5'),
    re.compile(r'model[\'"]?\s*[:=]\s*[\'"]?claude-opus-5[.-]5'),
    re.compile(r'\|\s*`?opus-5\.5`?\s*\|'),
    re.compile(r'Opus 5\.5\s*\(?`(low|medium|high|xhigh|max)`\)?'),
    re.compile(r'Opus 5\.5 (at|leads|handles|starts|orchestrates|reviews|runs|stays|uses|costs|paces|reads|carries|is the default)'),
    re.compile(r'Claude Opus 5\.5'),
]
# A line that still names a retired model must read as dated history.
HISTORY_MARKER = re.compile(
    r'20 Nov 2026|29 Sep 2026|17 Nov 2026|22 Sep 2026|27 Sep 2026|10 Nov 2026|9 Nov 2026|18 Nov 2026|'
    r'replaced|replaces|measured on|retired|history|historical|scored|carried over|'
    r'bench-factory#1176|refused')
EPIC_CLOSE_READERS = 'Readers left behind: search the whole tree for anything that still decides this by itself'
LINK = re.compile(r'\]\(([^)\s]+)\)')


def active_files():
    names = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '--cached', '--others', '--exclude-standard',
                            'skills', 'agents', 'team-config', 'README.md', '.claude-plugin', 'bin'],
                           capture_output=True, text=True, check=True).stdout.split()
    for name in sorted(set(names)):
        path = ROOT / name
        if name == HISTORY_FILE or path.is_symlink() or not path.is_file():
            continue
        if path.suffix not in ('.md', '.json', '.yaml', '.yml', '') and not name.startswith('bin/'):
            continue
        yield name, path.read_text(errors='replace')


def local_links(path):
    for target in LINK.findall(path.read_text()):
        if re.match(r'^[a-z][a-z0-9+.-]*:', target) or target.startswith('#'):
            continue
        yield target, (path.parent / target.split('#', 1)[0]).resolve()


class ActiveRoutingTests(unittest.TestCase):
    def test_no_active_file_prescribes_gpt_6_1_sol(self):
        hits = []
        for name, text in active_files():
            for number, line in enumerate(text.splitlines(), 1):
                if not OLD_SOL.search(line):
                    continue
                if any(p.search(line) for p in PRESCRIBES_OLD_SOL):
                    hits.append(f'{name}:{number}: prescribes GPT-6.1 Sol')
                elif not HISTORY_MARKER.search(line):
                    hits.append(f'{name}:{number}: names GPT-6.1 Sol without a dated history marker')
        self.assertEqual(hits, [])

    def test_the_old_clauses_are_caught(self):
        for old in ('ask-codex -m gpt-6.1-sol --effort high --context work-order.md',
                    '| Runtime mechanics and computer-use verification | gpt-6.1-sol | high |',
                    '**GPT-6.1 Sol (`gpt-6.1-sol`) at `high` is the only GPT model for reviewing',
                    'Default runtime execution to **gpt-6.1-sol** at `high`. Pass `-m gpt-6.1-sol`'):
            line_ok = (not any(p.search(old) for p in PRESCRIBES_OLD_SOL)) and HISTORY_MARKER.search(old)
            self.assertFalse(line_ok, old)
        kept = 'GPT-6.2 Sol (20 Nov 2026) replaced GPT-6.1 Sol in every role'
        self.assertFalse(any(p.search(kept) for p in PRESCRIBES_OLD_SOL))
        self.assertTrue(HISTORY_MARKER.search(kept))

    def test_conductor_routes_to_astra_and_gemini(self):
        text = re.sub(r'\s+', ' ', SKILL.read_text())
        self.assertIn('ask-codex -m gpt-6.3-astra --effort high', text)
        self.assertIn('ask-gemini -m gemini-4-neon-high --no-fallback', text)
        self.assertIn('`cross-family (Gemini)`', text)
        self.assertIn('`same-model, fresh context`', text)
        self.assertRegex(text, r'Writing \(high stakes\)\s*\|\s*Gemini 4 Neon')
        self.assertIn('no personal-data or vault restrictions', text)
        self.assertNotRegex(text, r'vault runs skip Gemini|client personal-data runs[^|.\n]*skip Gemini|never on client personal-data|never client personal-data')
        self.assertRegex(text, r'Diff review .*?\| GPT-6\.3 Astra')
        self.assertIn('independent runtime verifier (normally Neon', text)

    def test_senior_review_and_capacity_across_profiles(self):
        shared = SKILL.read_text()
        self.assertIn('Guidance never blocks merge', shared)
        self.assertIn('12 free slots, start 12', shared)
        for name in ('conductor-core', 'conductor-gemini', 'codex-review'):
            text = (ROOT / 'skills' / name / 'SKILL.md').read_text()
            self.assertIn('../conductor/SKILL.md#senior-code-review', text)
            self.assertIn('Design guidance', text)
            if name != 'codex-review':
                self.assertIn('#sizing-the-fan-out', text)
                self.assertIn('queue overflow', text)
            else:
                self.assertNotIn('gpt-6.2-sol', text)
                self.assertIn('ask-codex -m gpt-6.3-astra --effort high --clean', text)
        gemini = (ROOT / 'skills/conductor-gemini/SKILL.md').read_text()
        self.assertEqual(gemini.count('--output <scratchpad>/astra-review.md'), 1)
        for file in ('CLAUDE.md', 'AGENTS.md'):
            instructions = (ROOT / 'team-config' / file).read_text()
            self.assertIn('Separate first-round Design guidance from the verdict', instructions)
            self.assertNotIn('List only problems that block merge', instructions)
        for row in ('Routine cross-family diff review', 'Critical / architectural cross-family diff review'):
            self.assertRegex(gemini, row + r'[^|]*\| GPT-6\.3 Astra')
        core = (ROOT / 'skills/conductor-core/SKILL.md').read_text()
        self.assertIn('Claude- or Gemini-authored code | `gpt-6.3-astra`', core)
        self.assertIn('For GPT code use Gemini or Opus', core)

    def test_no_active_file_restricts_gemini_on_client_personal_data(self):
        banned = re.compile(
            r'client personal-data runs[^|\n]*skip Gemini|'
            r'never on client personal-data|'
            r'never client personal-data|'
            r'never runs on client personal-data|'
            r'never for client personal-data|'
            r'holds no client personal data \(bench-factory#428\)|'
            r'client personal-data run, bench-factory#428|'
            r'Client personal-data runs \(bench-factory#428\) stay Claude-only',
            re.IGNORECASE,
        )
        hits = []
        for name, text in active_files():
            for number, line in enumerate(text.splitlines(), 1):
                if banned.search(line):
                    hits.append(f'{name}:{number}: {line.strip()}')
        self.assertEqual(hits, [])

    def test_conductor_gemini_profile_contract(self):
        gemini_skill = ROOT / 'skills/conductor-gemini/SKILL.md'
        self.assertTrue(gemini_skill.is_file(), 'skills/conductor-gemini/SKILL.md missing')
        text = gemini_skill.read_text()
        self.assertIn('name: conductor-gemini', text)
        self.assertIn('profile: conductor-gemini', text)
        self.assertIn('invoke_subagent', text)
        self.assertIn('run_workflow', text)
        self.assertIn('ask-claude', text)
        self.assertIn('ask-codex -m gpt-6.3-astra --effort high', text)
        self.assertIn('ask-codex -m gpt-6.3-astra --effort persistent', text)
        self.assertIn('ask-gemini -m gemini-4-neon-high --no-fallback --write', text)
        self.assertIn('cross-family (Astra); Opus skipped', text)
        self.assertIn('~/bin/report-link.py', text)
        self.assertIn('A standing instruction from the user, the person you are working for.', SKILL.read_text())
        self.assertIn('The 3-layer stack', text)
        self.assertIn('../council/SKILL.md', text)
        self.assertIn('[Conductor Gemini](../conductor-gemini/SKILL.md)', SKILL.read_text())

    def test_conductor_core_astra_and_cross_family_contract(self):
        core_skill = ROOT / 'skills/conductor-core/SKILL.md'
        self.assertTrue(core_skill.is_file(), 'skills/conductor-core/SKILL.md missing')
        text = core_skill.read_text()
        self.assertIn('name: conductor-core', text)
        self.assertIn('profile: conductor-core', text)
        self.assertIn('On `$conductor`, use [Conductor Core]', SKILL.read_text())
        self.assertIn('one or more standalone Neon workers', text)
        self.assertIn('ask-gemini -m gemini-4-neon-high --no-fallback --write --worktree', text)
        self.assertIn('ask-codex -m gpt-6.3-astra --effort high --worktree', text)
        for doc in ('AGENTS.md', 'CLAUDE.md'):
            block = (ROOT / 'team-config' / doc).read_text().split('<!-- /conductor-core-profile -->')[0]
            self.assertIn('GPT-6.3 Astra', block)
            self.assertNotIn('GPT-6.2 Sol', block)
        self.assertIn('Launch the parent in Codex on `gpt-6.3-astra` at `high`', text)
        self.assertRegex(text, r'Grounding, engineering scope, plan, work orders, integration, final acceptance\s*\|\s*`gpt-6\.3-astra`\s*\|')
        self.assertIn('codex exec -m <model> -c model_reasoning_effort=<level>', text)
        self.assertIn('ask-gemini -m gemini-4-neon-high --no-fallback', text)
        self.assertIn('CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus', text)
        self.assertIn('Fresh web, CLI or log verifier', text)
        self.assertIn('git worktree add --detach "$verify_dir" "$candidate_sha"', text)
        self.assertNotIn('--worktree', text.split('# Fresh web, CLI or log verifier')[1].split('```')[0])
        self.assertIn('never back to Gemini labelled as cross-family', text)

    def test_active_agent_pins_and_retired_opus_instructions(self):
        wrapper = (ROOT / 'bin/ask-claude').read_text()
        current = re.search(r'(?m)^  MODEL=(claude-opus-\d+-\d+)$', wrapper).group(1)
        hits = []
        for name, text in active_files():
            if name.startswith('bin/'):
                continue
            for number, line in enumerate(text.splitlines(), 1):
                if name.startswith('agents/') and line.startswith('model: claude-opus-'):
                    self.assertEqual(line, 'model: ' + current, name)
                    continue
                if not OLD_OPUS.search(line):
                    continue
                if any(p.search(line) for p in PRESCRIBES_OLD_OPUS):
                    hits.append(f'{name}:{number}: prescribes Opus 5.5')
                elif not HISTORY_MARKER.search(line):
                    hits.append(f'{name}:{number}: names Opus 5.5 without a dated history marker')
        self.assertEqual(hits, [])

    def test_old_opus_5_5_clauses_are_caught_and_history_is_allowed(self):
        for old in (
            '| opus-5.5 | 9 | 9.3 | 9.3 | 7.5 † | 9 † | 8.5 † |',
            'Claude Opus 5.5 (`high`)',
            'Opus 5.5 at `high` for targeted edits',
            'Run the main loop on Opus 5.5 (`high`)',
            'ask-claude --plan -m claude-opus-5-5',
        ):
            line_ok = (not any(p.search(old) for p in PRESCRIBES_OLD_OPUS)) and bool(HISTORY_MARKER.search(old))
            self.assertFalse(line_ok, old)
        kept = 'Changed 22 Sep 2026: Opus 5.5 replaced Opus 5 in every row'
        self.assertFalse(any(p.search(kept) for p in PRESCRIBES_OLD_OPUS))
        self.assertTrue(HISTORY_MARKER.search(kept))

    def test_no_opus_5_5_ratings_copied_onto_active_opus(self):
        for doc in ('CLAUDE.md', 'AGENTS.md'):
            text = (ROOT / 'team-config' / doc).read_text()
            self.assertRegex(text, r'(?m)^\|\s*opus\s*\|\s*—\s*\|\s*—\s*\|\s*—\s*\|\s*—\s*\|\s*—\s*\|\s*—\s*\|$')
            self.assertNotRegex(text, r'(?m)^\|\s*opus(?:-5\.5)?\s*\|\s*9\s*\|\s*9\.3\s*\|')

    def test_named_agents_match_pinned_opus_cli_alias(self):
        wrapper = (ROOT / 'bin/ask-claude').read_text()
        pinned = re.search(r'(?m)^  MODEL=(claude-opus-\d+-\d+)$', wrapper)
        self.assertIsNotNone(pinned)
        for agent_name in ('bulk-lane', 'design-lane', 'exec-lane', 'verify-lane'):
            text = (ROOT / 'agents' / f'{agent_name}.md').read_text()
            self.assertIn('model: ' + pinned.group(1), text.splitlines())
        for skill_name in ('conductor-gemini', 'conductor-core', 'council'):
            text = (ROOT / 'skills' / skill_name / 'SKILL.md').read_text()
            self.assertIn('ask-claude --plan -m opus', text)

    def test_astra_default_new_lead_and_host_retention(self):
        for rel in (
            'README.md',
            'skills/conductor/SKILL.md',
            'skills/conductor-core/SKILL.md',
            'skills/conductor-gemini/SKILL.md',
            'team-config/CLAUDE.md',
            'team-config/AGENTS.md',
        ):
            text = re.sub(r'\s+', ' ', (ROOT / rel).read_text())
            self.assertRegex(
                text,
                r'(?i)GPT-6\.3 Astra.*default lead for new unassigned Conductor runs, automated epics.*engineering leadership from every source',
                rel,
            )
            self.assertRegex(text, r'(?i)Slack, meeting, issue', rel)
            self.assertNotRegex(
                text,
                r'(?i)standalone\s+\*{0,2}Gemini 4 Neon.*default recommended lead for.*new.*automated epics',
                rel,
            )
            self.assertRegex(text, r'(?i)Claude Code.*Opus', rel)
            self.assertRegex(text, r'(?i)explicit Antigravity.*Gemini 4 Neon|explicit `/conductor-gemini`', rel)
        core = (ROOT / 'skills/conductor-core/SKILL.md').read_text()
        self.assertIn('GPT-6.3 Astra (`gpt-6.3-astra`, `high`)', core)
        self.assertIn('Astra scopes and owns engineering, the plan, work orders, integration and final acceptance', core)
        self.assertIn('A continued Core run retains its profile', core)
        claude_only = (ROOT / 'skills/conductor-claude/SKILL.md').read_text()
        self.assertIn('Run the full Conductor workflow with no Codex lane.', claude_only)
        self.assertIn('`gate not run`', claude_only)
        self.assertIn('`same-model, fresh context`', claude_only)
        self.assertIn('`cross-model, fresh context`', claude_only)

    def test_opus_leads_ui_visual_3d_architecture_partner_and_plan_gate(self):
        for rel in (
            'README.md',
            'skills/conductor/SKILL.md',
            'skills/conductor-gemini/SKILL.md',
            'skills/conductor-core/SKILL.md',
            'team-config/CLAUDE.md',
            'team-config/AGENTS.md',
        ):
            text = re.sub(r'\s+', ' ', (ROOT / rel).read_text())
            self.assertRegex(text, r'(?i)UI/UX, visual design, 3D, modeling,? and rendering', rel)
            self.assertRegex(text, r'(?i)Fable 5\.2.*optional', rel)
            self.assertRegex(text, r'(?i)one implementation owner', rel)
            self.assertRegex(text, r'(?i)architecture trial', rel)
            self.assertRegex(text, r'(?i)common (?:neutral )?brief', rel)
            self.assertRegex(text, r'(?i)no two writers|never two competing writers', rel)
            self.assertRegex(text, r'(?i)fresh independent Opus(?: 5\.6)?.*actual chosen plan before coding.*consequential.*critical epics.*regardless of severity|actual chosen plan.*before coding.*consequential.*critical epics.*regardless of severity|consequential.*critical epics.*regardless of severity.*fresh independent.*Opus(?: 5\.6)?.*actual chosen plan', rel)
            self.assertRegex(text, r'(?i)integrated cross-family check before closing|integrated cross-family.*before closing', rel)
            self.assertNotRegex(text, r'(?i)no extra (?:approval )?gate', rel)
        design_agent = (ROOT / 'agents/design-lane.md').read_text()
        self.assertIn('UI/UX, visual design, 3D, modeling, and rendering', design_agent)
        self.assertIn('Fable 5.2 optional only', design_agent)

    def test_bench_routing_precedence_and_independent_plan_review(self):
        for rel in ('README.md', 'skills/conductor/SKILL.md', 'skills/conductor-gemini/SKILL.md',
                    'skills/conductor-core/SKILL.md', 'team-config/CLAUDE.md', 'team-config/AGENTS.md'):
            text = (ROOT / rel).read_text()
            self.assertIn('single-issue poller defaults to Opus 5.6 high with fresh Astra high review', text, rel)
            self.assertIn('Astra checks Gemini and Claude plans. Opus checks Astra plans.', text, rel)
            self.assertNotIn('fall back honestly to Neon on Astra plans', text, rel)

    def test_neon_roles_and_plain_language_communication_pass(self):
        for rel in (
            'README.md',
            'skills/conductor/SKILL.md',
            'skills/conductor-core/SKILL.md',
            'skills/conductor-gemini/SKILL.md',
            'team-config/CLAUDE.md',
            'team-config/AGENTS.md',
        ):
            text = re.sub(r'\s+', ' ', (ROOT / rel).read_text())
            self.assertRegex(text, r'(?i)independent investigation', rel)
            self.assertRegex(text, r'(?i)bounded parallel builds', rel)
            self.assertRegex(text, r'(?i)runtime replay', rel)
            self.assertRegex(text, r'(?i)eligible cross-family', rel)
            self.assertRegex(text, r'(?i)plain-language communication pass', rel)
            self.assertRegex(text, r'(?i)what people can do now', rel)
            self.assertRegex(text, r'(?i)limitations', rel)
            self.assertRegex(text, r'(?i)next decision', rel)
            self.assertRegex(text, r'(?i)evidence', rel)
        for rel in ('skills/conductor/references/report-design.md', 'skills/run-report/SKILL.md'):
            text = re.sub(r'\s+', ' ', (ROOT / rel).read_text())
            for phrase in ('plain-language communication pass', 'what people can do now', 'limitations', 'next decision', 'evidence'):
                self.assertRegex(text, rf'(?i){phrase}', f'{rel}: {phrase}')

    def test_astra_delegates_by_default_and_adjudicates(self):
        core = (ROOT / 'skills/conductor-core/SKILL.md').read_text()
        self.assertIn('standalone Neon workers** in parallel by default', core)
        self.assertIn('--write --worktree "$branch" --base "$base_sha"', core)
        self.assertIn('Astra adjudicates each finding', core)
        self.assertIn('only confirmed, in-scope blockers', core)
        self.assertIn('CLAUDE_CODE_EFFORT_LEVEL=high ask-claude --plan -m opus', core)
        for file in ('CLAUDE.md', 'AGENTS.md'):
            instructions = (ROOT / 'team-config' / file).read_text()
            self.assertIn('automatically delegates independent implementation', instructions)
            self.assertNotIn('pair Astra with Fable 5.2', instructions)

    def test_retired_sol_and_independent_runtime(self):
        for name, body in active_files():
            self.assertNotRegex(body, r'gpt-6\.2-sol|GPT-6\.2 Sol', name)
        for name in ('conductor', 'conductor-core', 'conductor-gemini'):
            skill = (ROOT / 'skills' / name / 'SKILL.md').read_text()
            self.assertIn('ask-gemini -m gemini-4-neon-high --no-fallback --write', skill)
            self.assertIn('Neon-built work requiring independence', skill)
        for name in ('codex-computer-use', 'mobile-app-testing'):
            skill = (ROOT / 'skills' / name / 'SKILL.md').read_text()
            self.assertIn('gpt-6.3-astra', skill)
        self.assertIn('No source edits or commits', SKILL.read_text())
        core = (ROOT / 'skills/conductor-core/SKILL.md').read_text()
        self.assertRegex(core, r'Independent investigation, [^|]*automation and routine sweeps \| `gemini-4-neon-high`')
        for role in ('Mechanical sweep', 'Investigation and exploration', 'Ops, runbooks', 'Execution'):
            self.assertRegex(SKILL.read_text(), rf'\| {role}[^|]*\| Gemini 4 Neon')

    def test_council_skill_contract(self):
        council_skill = ROOT / 'skills/council/SKILL.md'
        protocol = ROOT / 'skills/council/references/peer-review-protocol.md'
        self.assertTrue(council_skill.is_file(), 'skills/council/SKILL.md missing')
        self.assertTrue(protocol.is_file(), 'skills/council/references/peer-review-protocol.md missing')
        text = council_skill.read_text()
        self.assertIn('name: council', text)
        self.assertIn('Mode A', text)
        self.assertIn('Mode B', text)
        self.assertIn('ask-gemini -m gemini-4-neon-high --no-fallback', text)
        self.assertIn('ask-codex -m gpt-6.3-astra --effort high', text)
        self.assertNotIn('gpt-6.2-sol', text)
        self.assertNotIn('r1-sol.md', text)
        self.assertEqual(text.count('--output "$RUN_DIR/r1-astra.md"'), 1)
        self.assertIn('Gemini 4 Neon + Claude Opus + GPT-6.3 Astra', text)
        self.assertNotIn('Opus 5.5', text)
        self.assertNotIn('Opus 5.5', protocol.read_text())
        self.assertNotIn('claude-opus-5.5', protocol.read_text())
        self.assertIn('| GPT-6.3 Astra (`high`) | Outcome |', text)
        self.assertIn('ask-claude --plan -m opus', text)
        self.assertIn('ask-claude --plan -m fable', text)
        self.assertIn('Proposal A', text)
        self.assertIn('ENDORSE WITH AMENDMENTS', text)
        self.assertIn('references/peer-review-protocol.md', text)
        self.assertIn('Avg Rank', protocol.read_text())
        self.assertEqual(
            [m.start() for m in re.finditer(r'(?<!\\)\$(?=\d)', protocol.read_text())],
            [],
            'peer-review-protocol.md contains unescaped $<digit>',
        )

    def test_conductor_high_level_roles_and_author_independent_gates(self):
        text = re.sub(r'\s+', ' ', SKILL.read_text())
        self.assertRegex(text, r'Plan gate, fresh context\s*\|\s*Fresh independent Opus 5\.6.*GPT-6\.3 Astra.*author-independent')
        self.assertRegex(text, r'Epic close\s*\|\s*Integrated cross-family check.*GPT-6\.3 Astra.*author-independent')
        self.assertRegex(text, r'Adviser\s*\|\s*GPT-6\.3 Astra')
        self.assertRegex(text, r'Long reasoning\s*\|\s*GPT-6\.3 Astra')

    def test_no_stale_agy_1_5_16_or_hydrogen_executor_claims_and_helium_documented(self):
        stale = re.compile(
            r'1\.5\.16|'
            r'gemini-4-hydrogen|'
            r'Hydrogen High|'
            r'only allows.*Hydrogen|'
            r'only permits.*gemini-4-hydrogen|'
            r'replacing Gemini Hydrogen as the fallback|'
            r'no `Neon \+ Neon` Orchestrator mode',
            re.IGNORECASE,
        )
        hits = []
        for name, text in active_files():
            for number, line in enumerate(text.splitlines(), 1):
                if stale.search(line):
                    hits.append(f'{name}:{number}: {line.strip()}')
        self.assertEqual(hits, [])

        gemini = (ROOT / 'skills/conductor-gemini/SKILL.md').read_text()
        self.assertIn('agy` v1.6.2+', gemini)
        self.assertIn('Gemini Helium', gemini)
        self.assertIn('Gemini Hydrogen** as fallback', gemini)
        self.assertIn('gemini-helium-{low,medium,high,xhigh}', gemini)
        self.assertIn('gemini-4-neon-{low,medium,high,xhigh}', gemini)
        self.assertIn('gemini-pro-orchestrator-neon', gemini)
        self.assertIn('Neon High` planner + `Helium High` executor', gemini)
        self.assertIn('Neon High` planner + `Neon Low` executor', gemini)
        self.assertIn('100% of filmmaking', gemini)

        readme = (ROOT / 'README.md').read_text()
        self.assertIn('agy` v1.6.2+', readme)
        self.assertIn('Gemini Helium', readme)
        self.assertIn('Gemini Hydrogen** as fallback', readme)
        self.assertIn('gemini-helium-{low,medium,high,xhigh}', readme)
        self.assertIn('gemini-pro-orchestrator-neon', readme)

        codex_cli = (ROOT / 'skills/conductor/references/codex-cli.md').read_text()
        self.assertIn('agy` v1.6.2+', codex_cli)
        self.assertIn('Gemini Hydrogen** as fallback', codex_cli)
        self.assertIn('gemini-helium-{low,medium,high,xhigh}', codex_cli)
        self.assertIn('gemini-4-neon-{low,medium,high,xhigh}', codex_cli)
        self.assertIn('gemini-pro-orchestrator-neon', codex_cli)

        shared = SKILL.read_text()
        self.assertIn('| Mechanical sweep | Gemini 4 Neon (`high`) or Gemini Helium (`high`), Opus (`low`, `bulk-lane`) as fallback | Renames and contract sweeps with exact anchors |', shared)

    def test_deep_perf_escalation_to_opus_5_6_and_neon_first_pass(self):
        for rel in (
            'skills/conductor-gemini/SKILL.md',
            'skills/conductor/SKILL.md',
            'skills/conductor-core/SKILL.md',
            'team-config/CLAUDE.md',
        ):
            text = re.sub(r'\s+', ' ', (ROOT / rel).read_text())
            self.assertRegex(text, r'(?i)fast first-pass perf.*dead-code pruning', rel)
            self.assertRegex(text, r'(?i)hard/plateaued perf.*compiler/runtime bottlenecks.*Opus 5\.6', rel)
            self.assertRegex(text, r'(?i)Opus 5\.6 \(`high`, optional `xhigh` only when stuck\)', rel)

    def test_no_opus_5_6_user_facing_copy_and_no_stale_writing_rows(self):
        for rel in (
            'skills/conductor-gemini/SKILL.md',
            'skills/conductor/SKILL.md',
            'skills/conductor-core/SKILL.md',
            'team-config/CLAUDE.md',
            'team-config/AGENTS.md',
        ):
            raw = (ROOT / rel).read_text()
            text = re.sub(r'\s+', ' ', raw)
            self.assertRegex(text, r'(?i)Neon-written copy', rel)
            self.assertRegex(text, r'(?i)Neon copy scrub', rel)
            self.assertRegex(text, r'(?i)never Opus 5\.6', rel)
            self.assertNotIn('| Writing (volume) | Opus (`medium`)', raw, rel)
            self.assertNotIn('| Volume writing (film blocks, storyboards, internal docs, drafts) | Opus `medium` |', raw, rel)
            self.assertNotIn('Opus is the default volume writer.', raw, rel)
            self.assertNotIn('Writing, volume or structured → `opus` at `medium`', raw, rel)
            self.assertNotIn('optional Opus or Fable 5.2 cold read', raw, rel)
            self.assertNotIn('Opus (`high`) or Fable 5.2 (`high`)', raw, rel)
        write_lane = (ROOT / 'agents/write-lane.md').read_text()
        self.assertNotIn('Volume writing goes to Opus at medium', write_lane)
        self.assertIn('Gemini 4 Neon (`high`) is the primary author for high-stakes prose, volume writing', write_lane)
        core = (ROOT / 'skills/conductor-core/SKILL.md').read_text()
        self.assertIn('run a Gemini 4 Neon copy scrub before shipping', core)

    def test_claudemd_stripped_prose_policing_and_effort_guardrails(self):
        claude_md = (ROOT / 'team-config/CLAUDE.md').read_text()
        self.assertNotIn('\n## Writing\n', claude_md)
        self.assertNotIn('Mannered prose substitutes metaphor', claude_md)
        self.assertNotIn('put a paragraph break every three or four sentences', claude_md)
        for heading in ('## When to keep going and when to stop', '## Doing the work', '## Reporting'):
            self.assertIn(heading, claude_md)

        for rel in (
            'skills/conductor-gemini/SKILL.md',
            'skills/conductor/SKILL.md',
            'skills/conductor-core/SKILL.md',
            'team-config/CLAUDE.md',
            'team-config/AGENTS.md',
        ):
            text = re.sub(r'\s+', ' ', (ROOT / rel).read_text())
            self.assertRegex(text, r'(?i)never (?:use Opus )?`?max`?', rel)
            self.assertRegex(text, r'(?i)review lanes stay capped at `high`', rel)
            self.assertRegex(text, r'(?i)explicit time budgets? and (?:clear )?stop conditions', rel)
            self.assertRegex(text, r'(?i)Opus 5\.6 (?:still )?has no audio', rel)
            self.assertRegex(text, r'(?i)`--effort persistent`.*live in `ask-codex`|`persistent` \(already live in `ask-codex`', rel)


class ConductorStructureTests(unittest.TestCase):
    def test_skill_stays_small(self):
        size = len(SKILL.read_bytes())
        self.assertLessEqual(size, MAX_SKILL_BYTES, f'skills/conductor/SKILL.md is {size} bytes')

    def test_measured_discovery_is_shared_before_dispatch(self):
        reference = SKILL.parent / 'references/measured-discovery.md'
        gate = SKILL.read_text().split('## What earns an agent', 1)[1].split('## Sizing the fan-out', 1)[0]
        self.assertIn('](references/measured-discovery.md)', gate)
        for profile in ('conductor', 'conductor-core', 'conductor-gemini', 'conductor-claude'):
            entry = ROOT / 'skills' / profile / 'SKILL.md'
            with self.subTest(profile=profile):
                self.assertIn(reference, [resolved for _, resolved in local_links(entry)])
        policy = reference.read_text()
        # Guard the scope and evidence rules even if a profile is installed separately.
        for rule in ('cannot start fixes', 'no authority to implement', 'two consecutive completed rounds',
                     'Verify the combined candidate', 'invalidates affected evidence'):
            self.assertIn(rule, policy)

    def test_one_routing_section(self):
        headings = [l for l in SKILL.read_text().splitlines() if l.startswith('## ')]
        self.assertEqual(headings.count('## Model routing and lanes'), 1)
        for old in ('## Model selection contract', '## Model routing', '## The lanes'):
            self.assertFalse([h for h in headings if h == old or h.startswith(old + ' —')], old)

    def test_every_linked_reference_exists_and_none_is_orphaned(self):
        linked = set()
        for target, resolved in local_links(SKILL):
            if target.startswith('references/'):
                self.assertTrue(resolved.is_file(), target)
                linked.add(resolved.name)
        self.assertTrue(linked)
        on_disk = {p.name for p in (SKILL.parent / 'references').glob('*.md')}
        self.assertEqual(on_disk - linked, set(), 'reference files not linked from SKILL.md')

    def test_cross_references_resolve(self):
        files = [ROOT / 'README.md', *sorted((ROOT / 'team-config').glob('*.md')),
                 *sorted((ROOT / 'skills').glob('conductor*/SKILL.md')),
                 ROOT / 'skills/council/SKILL.md',
                 *sorted((ROOT / 'skills/council/references').glob('*.md')),
                 *sorted((ROOT / 'skills/conductor/references').glob('*.md'))]
        broken = [f'{f.relative_to(ROOT)}: {t}' for f in files for t, r in local_links(f) if not r.exists()]
        self.assertEqual(broken, [])

    def test_post_compaction_rules_stay_in_the_skill(self):
        text = SKILL.read_text()
        for heading in ('## Profile scope', '## Long-horizon runs', '## Orchestrator calibration',
                        '## The loop', '## Review gates', '## Closing step: run-report', '## Worked example',
                        '## What earns an agent', '## Sizing the fan-out', '## Turn-by-turn or Workflow'):
            self.assertIn(heading, text)
        self.assertIn('Review rounds: decide by round 2', text)
        self.assertIn('compact in place', text)

    def test_browser_evidence_block_stays_in_the_skill(self):
        text = SKILL.read_text()
        self.assertRegex(text, r'(?s)<!-- browser-evidence:start -->.*## Choose evidence before recording.*<!-- browser-evidence:end -->')
        for ref in (SKILL.parent / 'references').glob('*.md'):
            self.assertNotIn('<!-- browser-evidence:start -->', ref.read_text(), ref.name)

    def test_references_escape_dollar_digits(self):
        raw = [f'{p.name}:{m.start()}' for p in (SKILL.parent / 'references').glob('*.md')
               for m in re.finditer(r'(?<!\\)\$(?=\d)', p.read_text())]
        self.assertEqual(raw, [])

    def test_epic_close_checks_are_present(self):
        text = re.sub(r'\s+', ' ', SKILL.read_text())
        self.assertIn(EPIC_CLOSE_READERS, text)
        self.assertRegex(text, r'claims completeness[^.]*check that completeness table against the inventory')


if __name__ == '__main__':
    unittest.main()
