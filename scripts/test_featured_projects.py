"""Guard synchronization boundaries and unsafe or incomplete project metadata."""
import json
from pathlib import Path
import tempfile
import unittest
from build_featured_projects import START, END, cards, synchronize


class FeaturedProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'projects').mkdir()
        (self.root / 'shot.jpg').write_bytes(b'fixture')
        self.projects = [dict(name=n, category='Demo', image='shot.jpg', description='A <safe> description',
                              stack='React', demo='https://example.com', source='https://github.com/Pranjhi/demo')
                         for n in ('One', 'Two')]
        (self.root / 'projects/featured.json').write_text(json.dumps(self.projects))
        (self.root / 'README.md').write_text('Keep header\n' + START + '\nstale\n' + END + '\nKeep footer')

    def test_sync_preserves_surroundings_and_is_idempotent(self):
        self.assertTrue(synchronize(self.root))
        content = (self.root / 'README.md').read_text()
        self.assertTrue(content.startswith('Keep header\n' + START))
        self.assertTrue(content.endswith(END + '\nKeep footer'))
        self.assertIn('&lt;safe&gt;', content)
        self.assertFalse(synchronize(self.root))
        self.assertFalse(synchronize(self.root, check=True))

    def test_stale_check_does_not_modify_readme(self):
        old = (self.root / 'README.md').read_text()
        with self.assertRaises(ValueError): synchronize(self.root, check=True)
        self.assertEqual((self.root / 'README.md').read_text(), old)

    def test_invalid_manifest_cannot_overwrite_readme(self):
        for changes in ({'image': '../outside.jpg'}, {'demo': 'javascript:alert(1)'},
                        {'source': 'https://user:secret@github.com/Pranjhi/demo'}, {'description': ''}):
            project = {**self.projects[0], **changes}
            with self.subTest(changes=changes), self.assertRaises(ValueError): cards([project, self.projects[1]], self.root)
        with self.assertRaises(ValueError): cards([self.projects[0]], self.root)

    def test_missing_or_duplicate_markers_fail_before_writing(self):
        for content in ('No markers', START + START + END):
            (self.root / 'README.md').write_text(content)
            with self.assertRaises(ValueError): synchronize(self.root)
            self.assertEqual((self.root / 'README.md').read_text(), content)

    def test_source_is_a_repository_not_a_profile_or_issue(self):
        for source in ('https://github.com/Pranjhi', 'https://github.com/Pranjhi/demo/issues/1',
                       'https://github.com/Pranjhi/demo?token=example'):
            with self.subTest(source=source), self.assertRaises(ValueError):
                cards([{**self.projects[0], 'source': source}, self.projects[1]], self.root)

    def test_screenshot_must_be_an_image_not_an_existing_document(self):
        with self.assertRaises(ValueError):
            cards([{**self.projects[0], 'image': 'README.md'}, self.projects[1]], self.root)

    def test_optional_project_notes_are_local_and_existing(self):
        (self.root / 'projects/one.md').write_text('# One')
        output = cards([{**self.projects[0], 'details': 'projects/one.md'}, self.projects[1]], self.root)
        self.assertIn('href="projects/one.md"', output)
        for path in ('../outside.md', 'projects/missing.md', 'shot.jpg', ''):
            with self.subTest(path=path), self.assertRaises(ValueError):
                cards([{**self.projects[0], 'details': path}, self.projects[1]], self.root)
