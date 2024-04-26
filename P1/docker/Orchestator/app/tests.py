"""import unittest
from app import *

class TestStringMethods(unittest.TestCase):

    def test_hello(self):
        direccion_cluster = 'http://' + "localhost" + ':30760'
        ELASTIC_USER = "IC4302"
        ELASTIC_PASSWORD = "dev"
        credenciales = {'basic_auth': (ELASTIC_USER, ELASTIC_PASSWORD)}

        self.assertTrue(conectarElastic(direccion_cluster, credenciales))

if __name__ == 'main':
    unittest.main()"""