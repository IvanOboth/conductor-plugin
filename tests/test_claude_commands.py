"""Claude launcher modes and per-command permissions."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

LAUNCHER = Path(__file__).resolve().parents[1] / 'bin/ask-claude'


class CommandPermissions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.args = Path(tmp.name) / 'args'
        cli = Path(tmp.name) / 'claude'
        cli.write_text('''#!/usr/bin/env python3
import json, os, sys
with open(os.environ["ARGS"], "w") as f:
    json.dump(sys.argv[1:], f)
''')
        cli.chmod(0o755)
        self.env = dict(os.environ, PATH=tmp.name + os.pathsep + os.environ['PATH'],
                        CLAUDE_CONFIG_DIR=tmp.name, ARGS=str(self.args))

    def launch(self, *args):
        return subprocess.run(['bash', str(LAUNCHER), *args], env=self.env,
                              input='', capture_output=True, text=True, timeout=10)

    def test_explicit_write_in_both_output_modes(self):
        for extra in [[], ['--stream']]:
            with self.subTest(extra=extra):
                p = self.launch('--write', '-m', 'opus', *extra, 'run checks')
                self.assertEqual(p.returncode, 0, p.stderr)
                argv = json.loads(self.args.read_text())
                self.assertEqual(argv.count('--permission-mode'), 1)
                self.assertEqual(argv[argv.index('--permission-mode')+1], 'bypassPermissions')
                self.assertNotIn('--allowedTools', argv)
                self.assertEqual(argv[-1], 'run checks')

    def test_write_never_overrides_another_mode_or_scoped_grant(self):
        for other in [['--plan'], ['--accept-edits'], ['--allow-command', 'pnpm lint:tokens']]:
            for args in [['--write', *other], [*other, '--write']]:
                with self.subTest(args=args):
                    p = self.launch(*args, 'probe')
                    self.assertEqual(p.returncode, 2, p.stderr)
                    self.assertFalse(self.args.exists())

    def test_literal_prompt_cannot_select_write(self):
        p = self.launch('--plan', '--', '--write')
        self.assertEqual(p.returncode, 0, p.stderr)
        argv = json.loads(self.args.read_text())
        self.assertEqual(argv[argv.index('--permission-mode')+1], 'plan')
        self.assertEqual(argv[-1], '--write')

    def test_dispatch_instructions_distinguish_implementation_and_review(self):
        for name in ['conductor', 'conductor-core', 'conductor-gemini']:
            with self.subTest(name=name):
                doc = (LAUNCHER.parents[1] / 'skills' / name / 'SKILL.md').read_text()
                self.assertIn('ask-claude --write -m opus', doc)
                self.assertIn('--plan', doc)
                self.assertNotIn('ask-claude --accept-edits -m opus', doc)

    def test_exact_rules_in_both_output_modes(self):
        commands = ['pnpm lint:tokens', 'node scripts/design-tokens.mjs --check',
                    '~/bin/bench-test-run -- pnpm exec vitest run app.test.ts']
        for mode in [[], ['--stream']]:
            flags = [arg for cmd in commands for arg in ('--allow-command', cmd)]
            p = self.launch(*mode, '--accept-edits', '-m', 'opus', *flags, 'run checks')
            self.assertEqual(p.returncode, 0, p.stderr)
            argv = json.loads(self.args.read_text())
            i = argv.index('--allowedTools')
            self.assertEqual(argv[i+1:i+1+len(commands)], [f'Bash({c})' for c in commands])
            self.assertEqual(argv[argv.index('--permission-mode')+1], 'acceptEdits')
            self.assertEqual(argv[-1], 'run checks')

    def test_existing_modes_get_no_new_rules(self):
        for flags, mode in [([], 'default'), (['--plan'], 'plan'), (['--accept-edits'], 'acceptEdits')]:
            p = self.launch(*flags, 'probe')
            self.assertEqual(p.returncode, 0, p.stderr)
            argv = json.loads(self.args.read_text())
            self.assertNotIn('--allowedTools', argv)
            self.assertEqual(argv[argv.index('--permission-mode')+1], mode)

    def test_refuse_ambiguous_permissions_before_launch(self):
        grant = ['--allow-command', 'pnpm lint:tokens']
        for args in [grant, ['--plan', *grant], ['--accept-edits', '--plan', *grant],
                     ['--plan', '--accept-edits', *grant], ['--accept-edits', '--allow-command']]:
            with self.subTest(args=args):
                p = self.launch(*args)
                self.assertEqual(p.returncode, 2, p.stderr)
                self.assertFalse(self.args.exists())

    def test_reject_patterns_and_multiple_rules(self):
        for command in ['', ' ', '*', 'pnpm *', 'node:*', 'node x) Bash(*',
                        'pnpm lint,Edit', 'pnpm lint\nnode x', 'pnpm lint && node x',
                        'node $(pwd)', '--plan', 'pnpm test; echo done']:
            with self.subTest(command=command):
                p = self.launch('--accept-edits', '--allow-command', command, 'probe')
                self.assertEqual(p.returncode, 2, p.stderr)
                self.assertFalse(self.args.exists())


if __name__ == '__main__':
    unittest.main()
