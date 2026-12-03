"""Regression coverage for language statistics; no fabricated skill ratings."""
import unittest
from unittest.mock import patch
from update_activity import language_shares, fetch
class LanguageTests(unittest.TestCase):
    def test_actual_bytes_determine_shares(self):
        self.assertEqual(language_shares({'JavaScript':900,'Python':100}),[('JavaScript',90.0),('Python',10.0)])
    def test_other_languages_keep_the_real_denominator(self):
        shares=language_shares({'A':50,'B':20,'C':15,'D':10,'E':4,'F':1},limit=3)
        self.assertEqual(shares[-1],('Other',15.0))
        self.assertAlmostEqual(sum(value for _,value in shares),100)
    def test_empty_or_invalid_data_is_not_invented(self):
        self.assertEqual(language_shares({}),[])
        self.assertEqual(language_shares({'empty':0}),[])
        with self.assertRaises(ValueError):language_shares({'bad':-1})
    def test_fetch_excludes_forks_from_language_totals(self):
        repos=[{'private':False,'fork':False,'full_name':'Pranjhi/original'},{'private':False,'fork':True,'full_name':'Pranjhi/fork'}]
        def response(path,payload=None):
            if path.startswith('users/'):return repos
            if path=='repos/Pranjhi/original/languages':return {'JavaScript':25}
            if path=='graphql':return {'data':{'user':{'contributionsCollection':{'contributionCalendar':{'weeks':[]}}}}}
            raise AssertionError('Unexpected API path: '+path)
        with patch('update_activity.api',side_effect=response):self.assertEqual(fetch()['languages'],{'JavaScript':25})
