"""Repository checks only. No simulator, DUT or qualification is assumed."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common_env"))
import run as repo


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name).resolve()

    def test_catalog_names_and_ids(self):
        config = json.loads(repo.CONFIG.read_text(encoding="utf-8"))
        path = self.tmp / "test.json"
        for bad in ({"tag": "ahb_lite"}, {"tag": "APB"}, {"tag": "../apb"}, {"tag": "toolongvip"},
                    {"id": "1"}, {"id": config["vips"][1]["id"]}, {"tag": config["vips"][1]["tag"]}):
            with self.subTest(bad=bad):
                data = dict(config, vips=[dict(config["vips"][0], **bad), config["vips"][1]])
                path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(ValueError):
                    repo.catalog(path)

    def test_bootstrap_repeatable_and_empty(self):
        path = self.tmp / "apb_vip"
        repo.scaffold(path)
        repo.scaffold(path)
        self.assertEqual({p.name for p in path.iterdir()},
                         {"spec", "hdl", "uvm", "base", "selftest", "examples", "sim"})
        for name in repo.LAYOUT:
            self.assertTrue((path / name).is_dir())
        self.assertFalse(any(p.is_file() for p in path.rglob("*")))

    def test_preserve_local_source(self):
        path = self.tmp / "apb_vip"
        path.mkdir()
        readme = path / "README.md"
        readme.write_text("existing", encoding="utf-8")
        with self.assertRaises(ValueError):
            repo.scaffold(path)
        self.assertEqual([readme], list(path.iterdir()))

    def test_keep_artifacts_external(self):
        for path in (repo.ROOT, repo.ROOT / "apb_vip/sim", repo.DEFAULT_FLOW / "build"):
            with self.assertRaises(ValueError):
                repo.outside_sources(path, repo.DEFAULT_FLOW)
        self.assertEqual(repo.outside_sources(self.tmp, repo.DEFAULT_FLOW), self.tmp)

    def test_planned_cannot_simulate(self):
        with patch.object(repo, "links", return_value={}), \
                patch.object(sys, "argv", ["run.py", "sim", "apb", "--out", str(self.tmp)]):
            with self.assertRaisesRegex(ValueError, "PLANNED"):
                repo.main()

    def test_only_registered_gitlinks(self):
        _, tags = repo.catalog()
        sha = "ab" * 20
        with patch.object(repo, "git", return_value=f"160000 {sha} 0\tapb_vip"):
            self.assertEqual(repo.links(tags), {"apb": sha})
            with self.assertRaises(ValueError):
                repo.links({})


if __name__ == "__main__":
    unittest.main(verbosity=2)
