"""Build or verify both provider downloads using only the Python standard library."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import argparse
import subprocess
import re

ROOT = Path(__file__).resolve().parent
SLUG = 'personal-aios'
COUNT = 16

def package(ai, code, verify):
    root = ROOT / ai
    files = {}
    # Ignore private local notes. New distributed files must be staged explicitly.
    tracked = subprocess.check_output(
        ['git', 'ls-files', '-z', '--', ai], cwd=ROOT
    ).decode().split('\0')
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    if subprocess.run(['git', 'diff', '--quiet', '--', ai, 'LICENSE'], cwd=ROOT).returncode:
        raise RuntimeError('Review unstaged edits. Build only from approved, staged files.')
    for rel in sorted(filter(None, tracked)):
        file = ROOT / rel
        if file.is_symlink():
            raise ValueError(f'Unexpected link: {file}')
        if not file.is_file():
            continue
        name = file.relative_to(root).as_posix()
        if file.suffix not in {'.md', '.txt'} or any(p.startswith('.') for p in file.relative_to(root).parts):
            raise ValueError(f'Unexpected file: {name}')
        data = subprocess.check_output(['git', 'show', ':' + rel], cwd=ROOT).decode('utf-8').replace('\r\n', '\n')
        other = r'\b(ChatGPT|OpenAI|Codex)\b' if ai == 'Claude' else r'\b(Claude|Anthropic)\b'
        if re.search(other + r'|\bco[- ]?work\b|vcinc|fp_ref|sub_confirmation', data, re.I):
            raise ValueError(f'Wrong edition or branding: {name}')
        files[name] = data.encode()
    files['LICENSE'] = subprocess.check_output(['git', 'show', ':LICENSE'], cwd=ROOT).replace(b'\r\n', b'\n')
    names = sorted(n for n in files if n.startswith('Prompts/'))
    assert len(names) == COUNT
    skill = files[f'{code}/{SLUG}/SKILL.md'].decode()
    assert skill.startswith('---\nname: ' + SLUG + '\n')
    for num, name in enumerate(names, 1):
        label = files[name].decode().splitlines()[0].split(' • ')[1]
        assert name.startswith(f'Prompts/{num:02}-')
        assert f'## {num:02} {label}' in skill
        assert f'{num:02}  {label}' in files['START HERE.txt'].decode()
    if SLUG == 'personal-aios':
        phases = files[f'{code}/{SLUG}/references/phases.md'].decode().split('\n\n', 1)[1]
        assert phases in files[names[0]].decode()
        assert re.findall(r'^### (\d+)\.', phases, re.M) == list('123456789')
        for dest in re.findall(r'Proposed file: ([^ ]+?\.md)\.', phases):
            assert 'Workspace/' + dest in files
        assert len([n for n in files if n.startswith('Workspace/')]) == 12
    else:
        review = files[f'{code}/{SLUG}/references/review.md'].decode().split('\n\n', 1)[1]
        assert '14-day' in review and 'Default off' in review
        assert all(review in files[n].decode() for n in [*names[:2], 'Model review.md'])
    out = ROOT / 'downloads' / f'{SLUG}-{ai.lower()}.zip'
    if not verify:
        out.parent.mkdir(exist_ok=True)
        with ZipFile(out, 'w') as z:
            for name, data in files.items():
                z.writestr(ZipInfo(f'{ai}/{name}'), data, compress_type=ZIP_DEFLATED)
    with ZipFile(out) as z:
        assert z.testzip() is None
        assert sorted(z.namelist()) == sorted(f'{ai}/{n}' for n in files)
        for name, data in files.items():
            assert z.read(f'{ai}/{name}') == data
    print(out.name, len(names), 'prompts,', len(files), 'files verified')
    return names

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='Check committed downloads without rewriting')
    args = parser.parse_args()
    claude = package('Claude', 'Claude Code', args.check)
    chatgpt = package('ChatGPT', 'Codex', args.check)
    assert claude == chatgpt
