import unittest
from app import *

class TestStringMethods(unittest.TestCase):
        
    def test_dividir_expresion(self):
        self.assertIsNotNone(dividirExpresion("%{transform->transformation->add_car}%"))
        print(dividirExpresion("%{transform->transformation->add_car}%"))


if __name__ == '__main__':
    unittest.main()