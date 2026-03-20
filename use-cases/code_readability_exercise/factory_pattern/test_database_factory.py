import unittest
from database_factory import DatabaseFactory


class TestDatabaseFactory(unittest.TestCase):

    def setUp(self):
        self.config = {
            'host': 'localhost',
            'port': 3306,
            'username': 'user',
            'password': 'pass',
            'database': 'test_db'
        }

    def test_mysql_creation(self):
        db = DatabaseFactory.create_connection('mysql', self.config)
        self.assertEqual(db.__class__.__name__, 'MySQLConnection')

    def test_postgresql_creation(self):
        db = DatabaseFactory.create_connection('postgresql', self.config)
        self.assertEqual(db.__class__.__name__, 'PostgreSQLConnection')

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            DatabaseFactory.create_connection('invalid_db', self.config)


if __name__ == '__main__':
    unittest.main()