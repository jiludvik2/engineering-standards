#!/usr/bin/env python3
"""Check this collection's package metadata, references and standalone boundaries."""

import argparse
from collections import Counter
from pathlib import Path
import re
import sys
from urllib.parse import unquote

SKILLS = ('audit-codebase', 'audit-tests')
PERSONAL_SKILLS = (
    'pstack', 'preflight', 'poteto-mode', 'pursue-goal', 'prepare-implementation',
    'deliver-outcome', 'resolve-issue',
    'define-change', 'design-solution', 'guide-decision', 'refine-skills',
    'skill-creator', 'create-readme', 'maintain-docs',
    'check_doc_claims', 'check_doc_claims.py', 'skill-check', 'repo-hygiene',
    'checkpoint.py', 'resume.mjs', 'skill_install.py',
)


def prose(text):
    lines = []
    fence = None
    for line in text.splitlines():
        match = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if match:
            marker = match[1]
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not line[match.end():].strip():
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return '\n'.join(lines)


def anchors(text):
    text = prose(text)
    found = set(re.findall(r'<a\s+(?:id|name)=[\"\']([^\"\']+)[\"\']', text))
    counts = Counter()
    for heading in re.findall(r'^ {0,3}#{1,6}\s+(.+?)\s*#*$', text, re.M):
        slug = re.sub(r'[^\w -]', '', heading.lower()).replace(' ', '-')
        number = counts[slug]
        found.add(slug + (f'-{number}' if number else ''))
        counts[slug] += 1
    return found


def links(text):
    text = re.sub(r'`[^`\n]+`', '', prose(text))
    targets = re.findall(r'!?\[[^\]\n]*\]\((<[^>]+>|[^\s)]+)(?:\s+[\"\'][^\n]*?[\"\'])?\)', text)
    targets.extend(re.findall(r'^ {0,3}\[[^\]\n]+\]:\s*(<[^>]+>|\S+)', text, re.M))
    return [target.strip('<>') for target in targets]


def validate(root):
    root = root.resolve()
    errors = []
    for path in root.rglob('*'):
        if '.git' not in path.relative_to(root).parts and path.is_symlink():
            errors.append(f'{path.relative_to(root)}: symbolic content is not portable')
    for name in SKILLS:
        entry = root / name / 'SKILL.md'
        if not entry.is_file() or entry.is_symlink() or not entry.resolve().is_relative_to(root):
            errors.append(f'{name}: missing regular SKILL.md')
            continue
        text = entry.read_text()
        parts = text.split('---', 2)
        if len(parts) != 3 or parts[0].strip():
            errors.append(f'{name}: missing frontmatter')
            continue
        front = parts[1]
        if not re.search(rf'^name:\s*{re.escape(name)}\s*$', front, re.M):
            errors.append(f'{name}: metadata name must match directory')
        description = re.search(r'^description:\s*(.+(?:\n[ \t]+.+)*)', front, re.M)
        if not description or not description[1].strip(' >|\n\t'):
            errors.append(f'{name}: description is empty')

    documents = sorted(root.rglob('*.md'))
    for path in documents:
        if '.git' in path.relative_to(root).parts:
            continue
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            errors.append(f'{path.relative_to(root)}: outward or symbolic document')
            continue
        text = path.read_text()
        label = str(path.relative_to(root))
        if path.name != 'ORIGIN.md':
            for name in PERSONAL_SKILLS:
                if re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', text, re.I):
                    errors.append(f'{label}: external personal dependency {name}')
        if re.search(r'/Users/|~/(?:\.codex|\.claude)', text):
            errors.append(f'{label}: private machine path')
        for target in links(text):
            if re.match(r'^[a-z][a-z0-9+.-]*:', target, re.I):
                continue
            local, _, fragment = unquote(target).partition('#')
            resolved = (path.parent / local).resolve() if local else path.resolve()
            if not resolved.is_relative_to(root):
                errors.append(f'{label}: reference leaves bundle: {target}')
            elif not resolved.exists():
                errors.append(f'{label}: missing target: {target}')
            elif fragment and (resolved.suffix != '.md' or fragment not in anchors(resolved.read_text())):
                errors.append(f'{label}: missing Markdown fragment: {target}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print('PASS: two skill entrypoints, metadata, local references and standalone boundaries')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
