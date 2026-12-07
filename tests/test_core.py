import json
from pathlib import Path
import unittest
from lisankit import normalize, strip_diacritics, tokenize, vocabulary

class CoreTests(unittest.TestCase):
    def test_diacritics(self):
        self.assertEqual(strip_diacritics('كِتَابٌ'), 'كتاب')
    def test_normalize(self):
        self.assertEqual(normalize('إِنْسَان'), 'انسان')
    def test_small_waw(self):
        fixture = Path(__file__).with_name('fixtures') / 'small-waw.json'
        case = json.loads(fixture.read_text(encoding='utf-8'))
        self.assertEqual(tokenize(case['input']), case['python'])

    def test_tokens(self):
        self.assertEqual(tokenize('مرحبا، عالم! 123'), ['مرحبا', 'عالم'])
    def test_vocabulary(self):
        self.assertEqual(vocabulary('كتاب كتاب قلم'), {'كتاب': 2, 'قلم': 1})
    def test_empty(self):
        self.assertEqual(tokenize(''), [])
        self.assertEqual(vocabulary(''), {})
    def test_canonical_hamza(self):
        self.assertEqual(strip_diacritics('ا\u0654'), 'أ')
    def test_preserve_alef(self):
        self.assertEqual(normalize('أَحْمَد', fold_alef=False), 'أحمد')
    def test_tatweel(self):
        self.assertEqual(tokenize('كـتاب'), ['كتاب'])
    def test_arabic_digits(self):
        self.assertEqual(tokenize('كتاب١٢قلم'), ['كتاب', 'قلم'])
    def test_symbols(self):
        self.assertEqual(tokenize('كتاب۞قلم'), ['كتاب', 'قلم'])
    def test_mixed_script(self):
        self.assertEqual(tokenize('abc كتاب xyz قلم'), ['كتاب', 'قلم'])
    def test_idempotence(self):
        text = 'إِنَّ العَرَبِيَّةَ'
        self.assertEqual(normalize(normalize(text)), normalize(text))
    def test_preserve_non_arabic(self):
        self.assertEqual(strip_diacritics('café'), 'café')
