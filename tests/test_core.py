import unittest
import json
from pathlib import Path
from openjustice import verify

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads((Path(__file__).parents[1]/'examples/synthetic.json').read_text())
    def test_match(self):
        result = verify(self.doc)
        self.assertEqual(result['status'], 'review_required')
        self.assertFalse(result['publication_authorized'])
    def test_wrong_quote(self):
        self.doc['claims'][0]['citations'][0]['quote'] = 'invented'
        self.assertEqual(verify(self.doc)['status'], 'blocked')
    def test_unknown_source(self):
        self.doc['claims'][0]['citations'][0]['source_id'] = 'missing'
        self.assertEqual(verify(self.doc)['status'], 'blocked')
    def test_spoof_host(self):
        self.doc['sources'][0]['url'] = 'https://www.legifrance.gouv.fr.example.org/'
        self.assertEqual(verify(self.doc)['status'], 'blocked')
    def test_missing_citations(self):
        self.doc['claims'][0]['citations'] = []
        self.assertEqual(verify(self.doc)['status'], 'blocked')
    def test_no_claims(self):
        self.doc['claims'] = []
        self.assertEqual(verify(self.doc)['status'], 'blocked')
    def test_duplicate_source(self):
        self.doc['sources'] *= 2
        with self.assertRaises(ValueError):
            verify(self.doc)
