import unittest
from config.neo4j_connector import get_neo4j_connector

class TestStringMethods(unittest.TestCase):

    def test_updateDoc(self):
        self.assertIsNotNone(get_neo4j_connector("movies","movies","neo4j+s://demo.neo4jlabs.com:7687"))

if __name__ == '__main__':
    unittest.main()