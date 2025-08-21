import unittest
from app import *

class TestStringMethods(unittest.TestCase):

    def test_updateDoc(self):
        self.assertIsNotNone(updateDoc(
            [{
                "cedu1a":"206150538",
                "nombre":"Nereo Campos",
                "id":"658",
                "provincia":"Cartago",
                "canton":"Cartago",
                "description": "Toyota Corollacross BWC-166,Blanco Perlado"
                },
            {
            "cedu1a":"369570589",
            "nombre":"Juan Perez",
            "id":"589",
            "provincia":"Alajuela",
            "canton":"Alajuela",
            "description":"Honda CRV HUJ-987,Dorado"}]
            ,'([a-zA-z]{3}-[0-9]{3})',"description",'1',"placa"))

if __name__ == '__main__':
    unittest.main()