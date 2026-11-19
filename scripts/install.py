#!/usr/bin/env python3
"""Copy the complete collection into an explicit agent skill directory."""

import argparse
from pathlib import Path
import shutil
import sys

from validate import SKILLS, validate


def install(source, target):
    source = source.resolve()
    target = target.expanduser().absolute()
    errors = validate(source)
    if errors:
        raise ValueError('Source validation failed:\n' + '\n'.join(errors))
    for name in SKILLS:
        if target.resolve().is_relative_to((source / name).resolve()):
            raise ValueError('Destination cannot be inside a source skill')
        destination = target / name
        if destination.exists() or destination.is_symlink():
            raise ValueError(f'Destination already exists: {destination}')
    target.mkdir(parents=True, exist_ok=True)
    installed = []
    for name in SKILLS:
        destination = target / name
        try:
            shutil.copytree(source / name, destination)
        except (OSError, shutil.Error) as error:
            created = ', '.join(str(path) for path in installed)
            raise ValueError(
                f'Installation stopped at {destination}: {error}. '
                f'Completed copies: {created or "none"}. '
                'Inspect any partial copy before retrying; existing files were not replaced.'
            ) from error
        installed.append(destination)
    return installed



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', type=Path, required=True, help='Agent skill directory to receive all four skills')
    args = parser.parse_args()
    try:
        installed = install(Path(__file__).resolve().parents[1], args.target)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    for path in installed:
        print(f'Installed {path.name}: {path}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
