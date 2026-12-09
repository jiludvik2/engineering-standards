import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from validate import SKILLS, validate


def run(script, *args):
    return subprocess.run([sys.executable, str(script), *map(str, args)], text=True, capture_output=True)


class CollectionToolsTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.base = Path(self.scratch.name)

    def fixture(self):
        root = self.base / 'source'
        for name in SKILLS:
            folder = root / name
            folder.mkdir(parents=True)
            (folder / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: A bounded assessment.\n---\n# Use this skill\n')
        return root

    def test_real_collection_validates(self):
        result = run(ROOT / 'scripts/validate.py')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_installed_bundle_survives_source_removal(self):
        source = self.base / 'collection'
        for name in SKILLS:
            shutil.copytree(ROOT / name, source / name)
        shutil.copytree(ROOT / 'scripts', source / 'scripts')
        target = self.base / 'consumer' / 'skills'
        result = run(source / 'scripts/install.py', '--target', target)
        self.assertEqual(result.returncode, 0, result.stderr)
        shutil.rmtree(source)
        self.assertEqual(validate(target), [])
        self.assertFalse(any(path.is_symlink() for path in target.rglob('*')))
        self.assertEqual({p.name for p in target.iterdir()}, set(SKILLS))
        self.assertTrue((target / 'audit-codebase' / 'assets' / 'betterleaks' / 'betterleaks.toml').is_file())
        self.assertTrue(os.access(target / 'audit-codebase' / 'assets' / 'betterleaks' / 'check-secrets.sh', os.X_OK))

    def test_existing_installation_is_preserved_before_any_copy(self):
        target = self.base / 'skills'
        old = target / SKILLS[-1]
        old.mkdir(parents=True)
        sentinel = old / 'unique.txt'
        sentinel.write_text('keep this work')
        result = run(ROOT / 'scripts/install.py', '--target', target)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(sentinel.read_text(), 'keep this work')
        self.assertEqual({p.name for p in target.iterdir()}, {SKILLS[-1]})

    def test_dangling_destination_link_is_not_replaced(self):
        target = self.base / 'skills'
        target.mkdir()
        link = target / SKILLS[0]
        link.symlink_to(self.base / 'missing')
        result = run(ROOT / 'scripts/install.py', '--target', target)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(link.is_symlink())
        self.assertEqual(len(list(target.iterdir())), 1)

    def test_metadata_name_must_match_package(self):
        source = self.fixture()
        entry = source / SKILLS[0] / 'SKILL.md'
        entry.write_text(entry.read_text().replace(SKILLS[0], 'wrong-name'))
        self.assertTrue(any('metadata name' in error for error in validate(source)))

    def test_missing_reference_fails_the_cli(self):
        source = self.fixture()
        (source / 'README.md').write_text('[Missing](not-here.md)\n')
        result = run(ROOT / 'scripts/validate.py', '--root', source)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('missing target', result.stderr)

    def test_local_anchor_accepts_valid_and_rejects_missing_fragment(self):
        source = self.fixture()
        readme = source / 'README.md'
        readme.write_text('# Guide\n[Read](#guide)\n')
        self.assertEqual(validate(source), [])
        readme.write_text('# Guide\n[Read](#missing)\n')
        self.assertTrue(any('fragment' in error for error in validate(source)))

    def test_reference_cannot_escape_bundle(self):
        source = self.fixture()
        (self.base / 'private.md').write_text('not part of the bundle')
        (source / 'README.md').write_text('[External](../private.md)\n')
        self.assertTrue(any('leaves bundle' in error for error in validate(source)))

    def test_personal_helper_dependency_is_detected(self):
        for dep in ('pstack:how', 'maintain-docs', 'check_doc_claims.py', 'skill-check'):
            with self.subTest(dep=dep):
                source = self.fixture()
                entry = source / SKILLS[0] / 'SKILL.md'
                entry.write_text(entry.read_text() + f'\nUse `{dep}`.\n')
                self.assertTrue(any('external personal dependency' in error for error in validate(source)))
                shutil.rmtree(source)

    def test_linked_directory_cannot_import_private_content(self):
        source = self.fixture()
        private = self.base / 'private'
        private.mkdir()
        (private / 'hidden.md').write_text('outside bundle')
        (source / SKILLS[0] / 'external').symlink_to(private, target_is_directory=True)
        self.assertTrue(any('symbolic content' in error for error in validate(source)))


if __name__ == '__main__':
    unittest.main()
