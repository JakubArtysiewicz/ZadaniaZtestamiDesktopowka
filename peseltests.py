import unittest
from pesel import peselPlec, czyPeselPoprawny

class MyTestCase(unittest.TestCase):
    def test_czy_kobieta(self):
        self.assertEqual("K", peselPlec(55030101103))
    def test_czy_mezczyzna(self):
        self.assertEqual("M", peselPlec(55030101133))
    def test_suma_kontrolna_poprawna(self):
        self.assertTrue(czyPeselPoprawny(55030101193))
    def test_suma_kontrolna_niepoprawna(self):
        self.assertFalse(czyPeselPoprawny(55030101194))
    def test_nie_zwraca_null(self):
        self.assertIsNotNone(czyPeselPoprawny(55030101193))
    def test_suma_kontrolna_pesel_zmieniona_cyfra(self):
        self.assertFalse(czyPeselPoprawny(55030101192))
    def test_suma_kontrolna_poprawna_dla_innego_pesel(self):
        self.assertTrue(czyPeselPoprawny(44051401458))
if __name__ == '__main__':
    unittest.main()
