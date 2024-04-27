import unittest
from app import *

class TestStringMethods(unittest.TestCase):
        
    def test_get_valores_query(self):
        self.assertIsNotNone(getValoresQueryMariaDB("SELECT %{field_description}% FROM %{table}% WHERE %{field_owner}% = %{doc_field}%"))
        print(getValoresQueryMariaDB("SELECT %{field_description}% FROM %{table}% WHERE %{field_owner}% = %{doc_field}%"))

if __name__ == '__main__':
    unittest.main()