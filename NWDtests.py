import unittest
from NWD import NWD

class MyTestCase(unittest.TestCase):
    def test_NWD_rowne_liczby(self):
        self.assertEqual(5, NWD(5,5))
    def test_NWD_pierwsza_wieksza(self):
        self.assertEqual(4, NWD(12,4))
    def test_NWD_druga_wieksza(self):
        self.assertEqual(4, NWD(4,12))
    def test_NWD_wzglednie_pierwsze_liczby(self):
        self.assertEqual(1, NWD(7,11))
    def test_NWD_wspolne_liczby(self):
        self.assertEqual(6, NWD(18,24))
    def test_NWD_pierwsza_liczba_jeden(self):
        self.assertEqual(1, NWD(1,15))
    def test_NWD_pierwsza_druga_jeden(self):
        self.assertEqual(1, NWD(21,1))
    def test_NWD_wielokrotnosc(self):
        self.assertEqual(12, NWD(36,12))
    def test_NWD_dwie_liczby_pierwsze(self):
        self.assertEqual(1, NWD(13,17))
if __name__ == '__main__':
    unittest.main()
