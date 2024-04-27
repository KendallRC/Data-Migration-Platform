import unittest
from app import *

class TestStringMethods(unittest.TestCase):

    def test_get_cant_groups(self):
        self.assertIsNotNone(getCantidadGroups(24, 8))
        print("Cantidad de grupos",getCantidadGroups(24, 8))

if __name__ == '__main__':
    unittest.main()