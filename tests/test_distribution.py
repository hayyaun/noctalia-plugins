"""Catalog and standalone publication consistency checks."""

import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DistributionTests(unittest.TestCase):
    def test_catalog_matches_manifest(self):
        with (ROOT / "catalog.toml").open("rb") as stream:
            catalog = tomllib.load(stream)
        self.assertEqual(len(catalog["plugin"]), 1)
        entry = catalog["plugin"][0]
        self.assertEqual(entry["id"], "hayyaun/dwork")
        folder = ROOT / entry["id"].split("/", 1)[1]
        with (folder / "plugin.toml").open("rb") as stream:
            manifest = tomllib.load(stream)
        for key in (
            "id", "name", "version", "author", "license", "icon", "description",
            "plugin_api", "tags", "dependencies",
        ):
            with self.subTest(key=key):
                self.assertEqual(entry[key], manifest[key])
        self.assertEqual(manifest["plugin_api"], 63)
        for kind in ("service", "panel", "widget", "shortcut"):
            for item in manifest[kind]:
                self.assertTrue((folder / item["entry"]).is_file())
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (folder / "LICENSE").read_bytes())

    def test_documentation_images_are_real_local_files(self):
        for readme in (ROOT / "README.md", ROOT / "dwork/README.md"):
            for image in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", readme.read_text()):
                with self.subTest(readme=readme.name, image=image):
                    target = readme.parent / image
                    self.assertTrue(target.is_file())
                    self.assertGreater(target.stat().st_size, 100)
                    self.assertIn(target.suffix.lower(), {".webp", ".png", ".jpg", ".jpeg", ".gif"})


if __name__ == "__main__":
    unittest.main()
