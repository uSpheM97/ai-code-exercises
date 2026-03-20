from database_factory import DatabaseFactory

config = {
    'host': 'localhost',
    'port': 3306,
    'username': 'db_user',
    'password': 'password123',
    'database': 'app_db',
    'use_ssl': True
}

db = DatabaseFactory.create_connection('mysql', config)
db.connect()