#!/usr/bin/env python3
"""Install shared skills: Claude/Antigravity symlinks and Codex discovery bootstrap."""
from datetime import datetime, timezone
from pathlib import Path
import errno
import os
import shutil
import sys
import tempfile


def _copy_entry(src, dst):
    if src.is_symlink():
        dst.symlink_to(os.readlink(src))
    elif src.is_dir():
        shutil.copytree(src, dst, symlinks=True)
    else:
        shutil.copy2(src, dst)


def _remove_entry(path):
    if path.is_symlink() or not path.is_dir():
        path.unlink()
    else:
        shutil.rmtree(path)


def _remove_replacement(target):
    if target.is_symlink():
        target.unlink()
    elif target.is_dir():
        # Only our newly created Codex entry exists here.
        for child in target.iterdir():
            child.unlink()
        target.rmdir()


def _restore_entry(saved, target, tag):
    restore_tmp = target.parent / f'.{target.name}.conductor-link-restore-{os.getpid()}-{tag}'
    try:
        try:
            os.rename(saved, restore_tmp)
        except OSError as exc:
            if exc.errno != errno.EXDEV:
                raise
            _copy_entry(saved, restore_tmp)
    except BaseException:
        if restore_tmp.exists() or restore_tmp.is_symlink():
            _remove_entry(restore_tmp)
        raise
    _remove_replacement(target)
    os.rename(restore_tmp, target)


RETIRED = ('how',)


def retire(skill):
    """Move entries an earlier release installed for a skill this plugin no longer has into the state folder."""
    home = Path.home()
    source = Path(__file__).resolve().parents[1] / 'skills' / skill
    roots = {Path(os.environ.get(var, home / default)) for var, default in
             (('CLAUDE_CONFIG_DIR', '.claude'), ('CODEX_HOME', '.codex'), ('GEMINI_CONFIG_DIR', '.gemini/config'))}
    for target in sorted(root / 'skills' / skill for root in roots):
        if target.is_symlink():
            ours = target.resolve() == source.resolve()
        else:
            entry = target / 'SKILL.md'
            ours = entry.is_file() and f'conductor-plugin/skills/{skill}/SKILL.md` now and follow that skill' in entry.read_text()
        if not ours:
            continue
        state = home / '.local/state/conductor-link'
        state.mkdir(parents=True, exist_ok=True, mode=0o700)
        backup = Path(tempfile.mkdtemp(prefix=f'retired-{skill}-', dir=state))
        if target.is_symlink():
            _copy_entry(target, backup / skill)
            target.unlink()
        else:
            shutil.move(str(target), str(backup / skill))
        print(f'Retired: {target} (kept in {backup})')


def main(skill="conductor"):
    source = (Path(__file__).resolve().parents[1] / 'skills' / skill).resolve()
    if not (source / 'SKILL.md').is_file():
        raise SystemExit(f'Missing canonical skill: {source}')
    home = Path.home()
    roots = [('claude', Path(os.environ.get('CLAUDE_CONFIG_DIR', home / '.claude'))),
             ('codex', Path(os.environ.get('CODEX_HOME', home / '.codex'))),
             ('gemini', Path(os.environ.get('GEMINI_CONFIG_DIR', home / '.gemini/config')))]
    if skill == 'conductor-claude':
        # A Claude-family-only profile has no meaning from a Codex or Antigravity parent.
        roots = [r for r in roots if r[0] == 'claude']
    targets = [(name, root / 'skills' / skill) for name, root in roots]
    # Preflight every target before modifying any of them.
    seen_destinations = {}
    for name, target in targets:
        resolved_dest = target.parent.resolve() / target.name
        if resolved_dest in seen_destinations:
            raise SystemExit(
                f'Refusing aliased skill destination: {seen_destinations[resolved_dest]} and {name} both resolve to {resolved_dest}'
            )
        seen_destinations[resolved_dest] = name
    pending = []
    try:
        source_ref = '~/' + str((source / 'SKILL.md').relative_to(home))
    except ValueError:
        source_ref = str(source / 'SKILL.md')
    codex_ref = str(Path(source_ref).parent.parent / 'conductor-core/SKILL.md')
    bootstrap = ('---\nname: conductor\ndescription: Use $conductor for Codex-led orchestration (default lead for new unassigned Conductor runs, automated epics and engineering leadership from every source). GPT-6.3 Astra (high) scopes and owns engineering, plan, work orders, integration and acceptance, with parallel Gemini 4 Neon workers (investigation, bounded builds, runtime replay, eligible reviews, plain-language communication passes) and Opus 5.6 (high) for UI/UX/visual/3D design (Fable optional), architecture comparison, and fresh pre-coding plan review on consequential/critical epics.\n---\n\n# Conductor\n\nRead `' + codex_ref + '` now and follow its Codex workflow. Resolve its references from there. Use `' + source_ref + '` for the shared sections it names.\n')
    titles = {'conductor-gemini': 'Conductor Gemini', 'conductor-core': 'Conductor Core', 'conductor-claude': 'Conductor Claude',
              'council': 'Council', 'mobile-app-testing': 'Mobile app testing', 'verify-skill-create': 'Create a verification skill',
              'verify-skill-maintain': 'Maintain a verification skill', 'feature-map-update': 'Update the feature map',
              'verify-skill-eval': 'Evaluate a guidance change',
              'journey-review': 'Review a user journey'}
    if skill in titles:
        description = (source / 'SKILL.md').read_text().split('\ndescription: ', 1)[1].split('\n', 1)[0]
        title = titles[skill]
        bootstrap = ('---\nname: ' + skill + '\ndescription: ' + description +
                     '\n---\n\n# ' + title + '\n\nRead `' + source_ref +
                     '` now and follow that skill. Resolve its references from the canonical source directory. This entry point shares the same instructions with Claude.\n')
    for name, target in targets:
        if name == 'codex' and not target.is_symlink() and (target / 'SKILL.md').is_file() and (target / 'SKILL.md').read_text() == bootstrap:
            print(f'Already current: {target} (Codex discovery entry)')
        elif name in ('claude', 'gemini') and target.is_symlink() and target.resolve() == source:
            print(f'Already linked: {target} -> {source}')
        else:
            if target.exists() and not target.is_dir() and not target.is_symlink():
                raise SystemExit(f'Refusing non-directory skill entry: {target}')
            pending.append((name, target))
    if not pending:
        return
    for _, target in pending:
        target.parent.mkdir(parents=True, exist_ok=True)
    state = home / '.local/state/conductor-link'
    state.mkdir(parents=True, exist_ok=True, mode=0o700)
    state.chmod(0o700)
    backup = Path(tempfile.mkdtemp(prefix=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S-'), dir=state))
    changed = []
    try:
        # Phase 1: Stage existing entries atomically on the same filesystem, then install new entries.
        for idx, (name, target) in enumerate(pending):
            saved = backup / name
            staged = None
            if target.exists() or target.is_symlink():
                staged = target.parent / f'.{target.name}.conductor-link-tmp-{os.getpid()}-{idx}-{backup.name}'
                target.rename(staged)
            changed.append([target, staged, saved, 'staged' if staged is not None else 'none'])
            if name == 'codex':
                target.mkdir()
                (target / 'SKILL.md').write_text(bootstrap)
                if (source / 'agents').is_dir():
                    (target / 'agents').symlink_to(source / 'agents', target_is_directory=True)
                print(f'Installed Codex discovery entry: {target} -> {source}')
            else:
                target.symlink_to(source, target_is_directory=True)
                if not (target / 'SKILL.md').samefile(source / 'SKILL.md'):
                    raise RuntimeError(f'Link verification failed: {target}')
                print(f'Linked: {target} -> {source}')
        # Phase 2: Archive staged originals into backup (same-FS rename, or cross-FS copy preserving symlinks).
        cross_fs_staged = []
        for entry in changed:
            target, staged, saved, status = entry
            if staged is None:
                continue
            try:
                os.rename(staged, saved)
                entry[3] = 'moved'
            except OSError as exc:
                if exc.errno != errno.EXDEV:
                    raise
                _copy_entry(staged, saved)
                cross_fs_staged.append(entry)
        # Phase 3: Remove cross-FS staged copies only after every backup copy is complete.
        for entry in cross_fs_staged:
            staged = entry[1]
            entry[3] = 'deleting_staged'
            _remove_entry(staged)
            entry[3] = 'moved'
    except BaseException:
        for target, staged, saved, status in reversed(changed):
            try:
                if status == 'staged' and staged is not None and (staged.exists() or staged.is_symlink()):
                    _remove_replacement(target)
                    staged.rename(target)
                elif status in ('moved', 'deleting_staged') and (saved.exists() or saved.is_symlink()):
                    _restore_entry(saved, target, backup.name)
                else:
                    _remove_replacement(target)
            except Exception as rollback_exc:
                print(f'Rollback failed for {target}: {rollback_exc}', file=sys.stderr)
        raise
    print(f'Previous installs preserved: {backup}')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    SKILLS = ['conductor', 'conductor-gemini', 'conductor-core', 'conductor-claude', 'council', 'mobile-app-testing', 'verify-skill-create',
              'verify-skill-maintain', 'feature-map-update', 'verify-skill-eval', 'journey-review']
    parser.add_argument('--skill', choices=SKILLS)
    args = parser.parse_args()
    for skill in ([args.skill] if args.skill else SKILLS):
        main(skill)
    if not args.skill:
        for skill in RETIRED:
            retire(skill)
