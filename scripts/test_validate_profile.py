"""Check failure detection for the profile's link and SVG validator."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from validate_profile import validate


class ProfileValidationTests(unittest.TestCase):
    def setUp(self):
        self.directory = TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        (self.root / "assets").mkdir()
        (self.root / "projects").mkdir()
        (self.root / "README.md").write_text("# Profile\n")

    def test_external_links_and_anchors_do_not_need_files(self):
        (self.root / "README.md").write_text("[Contact](mailto:user@example.com) [Web](https://example.com) [Skills](#skills)")
        self.assertEqual(validate(self.root), [])

    def test_missing_picture_source_is_reported(self):
        (self.root / "README.md").write_text('<picture><source srcset="assets/missing.svg" /></picture>')
        self.assertTrue(any("missing link target" in e for e in validate(self.root)))

    def test_project_can_link_back_to_readme(self):
        (self.root / "projects/demo.md").write_text("[Profile](../README.md)")
        self.assertEqual(validate(self.root), [])

    def test_encoded_paths_resolve(self):
        (self.root / "assets/a b.txt").write_text("asset")
        (self.root / "README.md").write_text("[Asset](assets/a%20b.txt)")
        self.assertEqual(validate(self.root), [])

    def test_link_cannot_escape_repository(self):
        (self.root / "README.md").write_text("[Outside](../outside.txt)")
        self.assertTrue(any("escapes repository" in e for e in validate(self.root)))

    def test_malformed_svg_is_reported(self):
        (self.root / "assets/broken.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg">')
        self.assertTrue(any("invalid SVG XML" in e for e in validate(self.root)))

    def test_non_svg_xml_is_rejected(self):
        (self.root / "assets/not-svg.svg").write_text("<root />")
        self.assertTrue(any("not an SVG" in e for e in validate(self.root)))

    def test_valid_svg_passes(self):
        (self.root / "assets/valid.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" />')
        self.assertEqual(validate(self.root), [])


if __name__ == "__main__":
    unittest.main()
