"""Exercise the copyable baseline with a real pinned scanner in disposable Git repos."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


BASELINE = Path(__file__).resolve().parents[1] / "audit-codebase" / "assets" / "betterleaks"


class SecretScanningTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        scanner = os.environ.get("BETTERLEAKS_BIN") or shutil.which("betterleaks")
        if not scanner:
            self.fail(
                "Install Betterleaks 1.10.1 or set BETTERLEAKS_BIN; tests do not download it"
            )
        self.real_scanner = str(Path(scanner).resolve())
        self.env = {
            "PATH": os.environ["PATH"],
            "HOME": str(self.repo),
            "BETTERLEAKS_BIN": self.real_scanner,
            "GIT_CONFIG_NOSYSTEM": "1",
        }
        required_version = os.environ.get("BETTERLEAKS_REQUIRED_VERSION")
        if required_version:
            self.env["BETTERLEAKS_REQUIRED_VERSION"] = required_version
        self.run_command("git", "init", "-q")
        self.run_command("git", "config", "user.name", "Synthetic test")
        self.run_command("git", "config", "user.email", "test@example.invalid")
        self.config = self.repo / ".security" / "betterleaks"
        shutil.copytree(BASELINE, self.config)
        self.runner = self.config / "check-secrets.sh"
        # Format-shaped test value, not an issued credential.
        self.secret = "ghp_" + "Ab3dE5fG7hI9jK1mN3pQ5rS7tU9vW1xY3zA5"

    def run_command(
        self, *args: str, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            args,
            cwd=self.repo,
            env=self.env,
            text=True,
            capture_output=True,
            check=check,
            timeout=30,
        )

    def stage(self, text: str) -> None:
        (self.repo / "settings.txt").write_text(text)
        self.run_command("git", "add", "settings.txt")

    def scan(self, mode: str = "staged") -> subprocess.CompletedProcess[str]:
        return self.run_command(str(self.runner), mode, check=False)

    def test_clean_staged_content_passes(self) -> None:
        self.stage('API_KEY="${OPENAI_API_KEY}"\n')
        result = self.scan()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.run_command("git", "commit", "-qm", "Clean content")
        result = self.scan("history")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_staged_secret_blocks_and_output_is_redacted(self) -> None:
        self.stage(f'GITHUB_TOKEN="{self.secret}"\n')
        result = self.scan()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("leaks found", result.stdout + result.stderr)
        self.assertNotIn(self.secret, result.stdout + result.stderr)

    def test_inline_allow_comment_does_not_bypass(self) -> None:
        self.stage(f'GITHUB_TOKEN="{self.secret}" # betterleaks:allow\n')
        self.assertNotEqual(self.scan().returncode, 0)

    def test_deleted_secret_is_still_found_in_history(self) -> None:
        self.stage(f'GITHUB_TOKEN="{self.secret}"\n')
        self.run_command("git", "commit", "-qm", "Synthetic credential")
        self.stage('API_KEY="${OPENAI_API_KEY}"\n')
        self.run_command("git", "commit", "-qm", "Remove synthetic credential")
        result = self.scan("history")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("leaks found", result.stdout + result.stderr)
        self.assertNotIn(self.secret, result.stdout + result.stderr)

    def test_missing_binary_and_version_bounds(self) -> None:
        self.env.pop("BETTERLEAKS_REQUIRED_VERSION", None)
        self.env["BETTERLEAKS_BIN"] = str(self.repo / "missing")
        self.assertNotEqual(self.scan().returncode, 0)

        for bad_version in ("dev", "0.0.0", "1.10.0", "2.0.0"):
            with self.subTest(version=bad_version):
                fake = self.repo / f"fake-{bad_version}"
                fake.write_text(
                    "#!/bin/sh\n"
                    f'if [ "${{1-}}" = "version" ]; then echo "{bad_version}"; exit 0; fi\n'
                    f'exec "{self.real_scanner}" "$@"\n'
                )
                fake.chmod(0o700)
                self.env["BETTERLEAKS_BIN"] = str(fake)
                self.assertNotEqual(self.scan().returncode, 0)

        # Compatible 1.x releases >= 1.10.1 pass locally by default,
        # while BETTERLEAKS_REQUIRED_VERSION enforces exact pinning (e.g., in CI).
        self.stage('API_KEY="${OPENAI_API_KEY}"\n')
        for compat_version in ("1.10.2", "v1.11.0"):
            with self.subTest(compat_version=compat_version):
                wrapper = self.repo / f"compat-{compat_version}"
                wrapper.write_text(
                    "#!/bin/sh\n"
                    f'if [ "${{1-}}" = "version" ]; then echo "{compat_version}"; exit 0; fi\n'
                    f'exec "{self.real_scanner}" "$@"\n'
                )
                wrapper.chmod(0o700)
                self.env["BETTERLEAKS_BIN"] = str(wrapper)
                self.env.pop("BETTERLEAKS_REQUIRED_VERSION", None)
                ok = self.scan()
                self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)

                self.env["BETTERLEAKS_REQUIRED_VERSION"] = "1.10.1"
                pinned = self.scan()
                self.assertNotEqual(pinned.returncode, 0)
                self.assertIn("Betterleaks 1.10.1 required", pinned.stderr)

                self.env["BETTERLEAKS_REQUIRED_VERSION"] = compat_version
                exact_ok = self.scan()
                self.assertEqual(
                    exact_ok.returncode, 0, exact_ok.stdout + exact_ok.stderr
                )

        # Verify caller-pinned mismatch fails against the real scanner.
        self.env["BETTERLEAKS_BIN"] = self.real_scanner
        self.env["BETTERLEAKS_REQUIRED_VERSION"] = "9.9.9"
        mismatch = self.scan()
        self.assertNotEqual(mismatch.returncode, 0)
        self.assertIn("Betterleaks 9.9.9 required", mismatch.stderr)

    def test_invalid_config_blocks(self) -> None:
        (self.config / "betterleaks.toml").write_text("invalid = [")
        self.assertNotEqual(self.scan().returncode, 0)

    def test_pre_commit_hook_blocks_commit(self) -> None:
        hook = self.repo / ".git" / "hooks" / "pre-commit"
        hook.write_text(
            "#!/bin/sh\nexec .security/betterleaks/check-secrets.sh staged\n"
        )
        hook.chmod(0o700)
        self.stage(f'GITHUB_TOKEN="{self.secret}"\n')
        result = self.run_command("git", "commit", "-qm", "Blocked secret", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotEqual(
            self.run_command(
                "git", "rev-parse", "--verify", "HEAD", check=False
            ).returncode,
            0,
        )

    def test_pre_push_blocks_before_objects_reach_remote(self) -> None:
        hook = self.repo / ".git" / "hooks" / "pre-push"
        hook.write_text(
            "#!/bin/sh\nexec .security/betterleaks/check-secrets.sh history\n"
        )
        hook.chmod(0o700)
        self.stage(f'GITHUB_TOKEN="{self.secret}"\n')
        self.run_command("git", "commit", "-qm", "Synthetic credential")
        self.stage('API_KEY="${OPENAI_API_KEY}"\n')
        self.run_command("git", "commit", "-qm", "Remove synthetic credential")
        head = self.run_command("git", "rev-parse", "HEAD").stdout.strip()
        with tempfile.TemporaryDirectory() as remote:
            self.run_command("git", "init", "--bare", "-q", remote)
            result = self.run_command(
                "git", "push", remote, "HEAD:refs/heads/test", check=False
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("leaks found", result.stdout + result.stderr)
            received = self.run_command(
                "git", "--git-dir", remote, "cat-file", "-e", head, check=False
            )
            self.assertNotEqual(received.returncode, 0)

    def test_narrow_exception_preserves_detection_elsewhere(self) -> None:
        config = self.config / "betterleaks.toml"
        with config.open("a") as stream:
            stream.write(
                "\n[[allowlists]]\n"
                'description = "Synthetic documented example only"\n'
                'targetRules = ["github-pat", "generic-api-key"]\n'
                'condition = "AND"\n'
                "paths = ['^docs/example.txt$']\n"
                f"regexes = ['^{self.secret}$']\n"
            )
        docs = self.repo / "docs"
        docs.mkdir()
        (docs / "example.txt").write_text(f'GITHUB_TOKEN="{self.secret}"\n')
        self.run_command("git", "add", "docs/example.txt")
        result = self.scan()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.stage(f'GITHUB_TOKEN="{self.secret}"\n')
        self.assertNotEqual(self.scan().returncode, 0)


if __name__ == "__main__":
    unittest.main()
