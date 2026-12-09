"""Data-integrity and failure-path tests for the historical contribution view."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
from activity_focus import checked_days, select_focus, focus_svg
from update_activity import render, fetch


def calendar(counts, start='2023-01-01'):
    start = dt.date.fromisoformat(start)
    return [{'date':(start+dt.timedelta(days=i)).isoformat(),'contributionCount':c} for i,c in enumerate(counts)]


class FocusTests(unittest.TestCase):
    def test_selects_active_days_not_one_large_recent_spike(self):
        values = [0]*1100
        for i in [20,30,50,80,100,150]: values[i] = 1
        values[-1] = 100
        source = calendar(values)
        selected = select_focus(source)
        self.assertEqual(sum(d['contributionCount']>0 for d in selected),6)
        self.assertEqual(sum(d['contributionCount'] for d in selected),6)
        self.assertTrue(any(d['contributionCount']==0 for d in selected))
        self.assertLessEqual(len(selected),182)
        self.assertGreaterEqual(len(selected),56)
        self.assertEqual(selected,[d for d in source if selected[0]['date']<=d['date']<=selected[-1]['date']])

    def test_ties_prefer_recent_evidence_and_no_activity_is_explicit(self):
        source=calendar([0]*700)
        selected=select_focus(source)
        self.assertEqual(selected[-1],source[-1])
        source[10]['contributionCount']=1
        source[-10]['contributionCount']=1
        self.assertEqual(sum(d['contributionCount'] for d in select_focus(source)),1)
        self.assertGreater(select_focus(source)[0]['date'],source[200]['date'])

    def test_duplicate_missing_fractional_boolean_negative_counts_fail(self):
        for source in [calendar([0,1])+calendar([0]),calendar([0,1])[::2]+calendar([1], '2023-01-03'),calendar([1.5]),calendar([True]),calendar([-1])]:
            with self.subTest(source=source),self.assertRaises(ValueError):checked_days(source)

    def test_svg_has_exact_counts_in_all_four_variants(self):
        source=calendar(([0,1,0,4,0,10,0]*40))
        expected={d['date']:str(d['contributionCount']) for d in select_focus(source)}
        for dark in (False,True):
            for mobile in (False,True):
                svg=focus_svg(source,source[-1]['date'],dark,mobile)
                root=ET.fromstring(svg)
                actual={e.attrib['data-date']:e.attrib['data-count'] for e in root.iter() if 'data-date' in e.attrib}
                self.assertEqual(actual,expected)
                self.assertIn('prefers-reduced-motion:reduce',svg)
                self.assertIn('Historical focus',svg)
                self.assertNotIn('<script',svg)
                self.assertNotIn('https://',svg)

    def test_failed_late_render_preserves_every_previous_snapshot(self):
        source=calendar([0,1,0]*30)
        data={'repos':[],'languages':{},'days':source,'history_days':source,'updated':source[-1]['date']}
        with tempfile.TemporaryDirectory() as temp:
            assets=Path(temp)/'assets';assets.mkdir()
            old=assets/'activity.svg';old.write_text('last successful snapshot')
            with patch('update_activity.focus_svg',side_effect=RuntimeError('late render failure')):
                with self.assertRaises(RuntimeError):render(data,assets)
            self.assertEqual(old.read_text(),'last successful snapshot')
            self.assertEqual(list(assets.iterdir()),[old])

    def test_snake_is_decorative_and_inactive_calendars_do_not_animate(self):
        for counts in ([0]*80, [0]*30+[1]+[0]*49):
            svg = focus_svg(calendar(counts), '2023-03-21')
            self.assertNotIn('class="snake"', svg)
        source = calendar([0,1,0,4]*25)
        for dark in (False, True):
            for mobile in (False, True):
                svg = focus_svg(source, source[-1]['date'], dark, mobile)
                root = ET.fromstring(svg)
                segments = [e for e in root.iter() if e.attrib.get('class') == 'snake-segment']
                self.assertEqual(len(segments), 4)
                self.assertIn('18s linear infinite', svg)
                self.assertIn('.snake{display:none}', svg)
                self.assertIn('aria-hidden="true"', svg)
                self.assertEqual(sum(int(e.attrib['data-count']) for e in root.iter() if 'data-count' in e.attrib),
                                 sum(d['contributionCount'] for d in select_focus(source)))

    def test_api_failure_cannot_overwrite_snapshot(self):
        with tempfile.TemporaryDirectory() as temp:
            old=Path(temp)/'activity.svg';old.write_text('known-good')
            with patch('update_activity.api',side_effect=RuntimeError('GitHub unavailable')):
                with self.assertRaises(RuntimeError):render(fetch(),temp)
            self.assertEqual(old.read_text(),'known-good')

    def test_recent_history_disagreement_is_rejected(self):
        recent=calendar([1,0]);history=calendar([2,0])
        with self.assertRaises(ValueError):render({'repos':[],'days':recent,'history_days':history,'updated':recent[-1]['date']})

    def test_snapshot_reproduces_source_counts_without_private_metadata(self):
        source=calendar([0,1,4,0]*30)
        data={'repos':[],'days':source,'history_days':source,'updated':source[-1]['date']}
        with tempfile.TemporaryDirectory() as temp:
            render(data,temp)
            saved=json.loads((Path(temp)/'activity-data.json').read_text())
            self.assertEqual(saved['history_days'],source)
            self.assertNotIn('email',saved)
            self.assertNotIn('token',saved)


if __name__=='__main__':unittest.main()
