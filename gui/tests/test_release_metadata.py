"""Verify Decky plugin metadata stays aligned with the server release version."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class TestReleaseMetadata(unittest.TestCase):
    def test_versions_and_repo_identity_match(self):
        init_py = (ROOT / "server" / "blockslot_server" / "__init__.py").read_text(encoding="utf-8")
        match = re.search(r'^__version__\s*=\s*"([^"]+)"', init_py, re.MULTILINE)
        self.assertIsNotNone(match, "__version__ missing from server/blockslot_server/__init__.py")
        server_ver = match.group(1)

        pkg = json.loads((ROOT / "decky" / "package.json").read_text(encoding="utf-8"))
        plg = json.loads((ROOT / "decky" / "plugin.json").read_text(encoding="utf-8"))

        self.assertEqual(pkg.get("version"), server_ver)
        self.assertEqual(plg.get("version"), server_ver)
        self.assertEqual(
            (pkg.get("repository") or {}).get("url"),
            "git+https://github.com/datbird/blockslot.git",
        )
        self.assertEqual(
            (plg.get("publish") or {}).get("image"),
            "https://raw.githubusercontent.com/datbird/blockslot/main/assets/blockslot.png",
        )


if __name__ == "__main__":
    unittest.main()
