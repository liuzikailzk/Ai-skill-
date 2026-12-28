import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from project_guide import build, NAME, collect


class GuideTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "交付"
        self.root.mkdir()
        self.table = self.root / "2集逐集索引.csv"
        self.table.write_text('集数,场次\n1,"1-1,1-2"\n2,2-1\n', encoding="utf-8-sig")
        self.meta = self.root / "project-manifest.json"

    def setup_manifest(self, **kw):
        self.meta.write_text(json.dumps(kw), encoding="utf-8")

    def test_count_data_escape_and_relative_links(self):
        (self.root.parent / "draft #1.docx").touch()
        self.setup_manifest(project="</script><script>bad()", episodes=2, modified="draft #1.docx")
        (self.root / "场景资产台账.csv").write_text("场景,集数\n房间,1", encoding="utf-8")
        build(self.root)
        self.assertEqual(build(self.root, True)["tables"]["2集逐集索引"], 2)
        text = (self.root / NAME).read_text(encoding="utf-8")
        self.assertNotIn("</script><script>bad()", text)
        self.assertIn("../draft%20%231.docx", text)
        self.assertNotIn(str(self.root), text)
        self.assertEqual(collect(self.root)["tabs"]["逐集索引"][0]["rows"][0],["1","1-1,1-2"])

    def test_missing_outdated_and_mismatch(self):
        with self.assertRaises(ValueError):
            build(self.root, True)
        build(self.root)
        self.table.write_text("集数\n1\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            build(self.root, True)
        self.setup_manifest(episodes=2, required_files=["缺件.csv"])
        self.assertEqual(len(build(self.root)["warnings"]), 2)
        with self.assertRaises(ValueError):
            build(self.root, True)

    def test_never_replace_foreign_html_or_malformed_data(self):
        old = self.root / NAME
        old.write_text("legacy", encoding="utf-8")
        with self.assertRaises(ValueError):
            build(self.root)
        self.assertEqual(old.read_text(encoding="utf-8"), "legacy")
        self.table.write_text("one,two\n1,2,3", encoding="utf-8")
        with self.assertRaises(ValueError):
            collect(self.root)

    def test_only_provided_sections(self):
        self.setup_manifest(mode="review", sections={"自定义.csv":"专项复核"})
        (self.root / "自定义.csv").write_text("段落\n1", encoding="utf-8")
        (self.root / "修改建议汇总.csv").write_text("类别\n核对", encoding="utf-8")
        data = collect(self.root)
        self.assertIn("专项复核", data["tabs"])
        self.assertIn("修改建议", data["tabs"])
        self.assertNotIn("修改了什么", data["tabs"])
        self.assertNotIn("场景资产", data["tabs"])
