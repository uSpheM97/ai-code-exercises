class BaseDatabaseConnection:
    """Base class for all database connections."""

    def __init__(self, config):
        self.config = config

    def connect(self):
        raise NotImplementedError("Subclasses must implement connect()")


class MySQLConnection(BaseDatabaseConnection):
    def connect(self):
        cfg = self.config
        connection_string = f"mysql://{cfg['username']}:{cfg['password']}@{cfg['host']}:{cfg['port']}/{cfg['database']}"
        connection_string += f"?charset={cfg.get('charset', 'utf8')}"
        connection_string += f"&connectionTimeout={cfg.get('connection_timeout', 30)}"

        if cfg.get('use_ssl'):
            connection_string += "&useSSL=true"

        print(f"MySQL Connection: {connection_string}")
        print("Connection successful!")
        return connection_string


class PostgreSQLConnection(BaseDatabaseConnection):
    def connect(self):
        cfg = self.config
        connection_string = f"postgresql://{cfg['username']}:{cfg['password']}@{cfg['host']}:{cfg['port']}/{cfg['database']}"

        if cfg.get('use_ssl'):
            connection_string += "?sslmode=require"

        print(f"PostgreSQL Connection: {connection_string}")
        print("Connection successful!")
        return connection_string


class MongoDBConnection(BaseDatabaseConnection):
    def connect(self):
        cfg = self.config
        connection_string = f"mongodb://{cfg['username']}:{cfg['password']}@{cfg['host']}:{cfg['port']}/{cfg['database']}"
        connection_string += f"?retryAttempts={cfg.get('retry_attempts', 3)}"
        connection_string += f"&poolSize={cfg.get('pool_size', 5)}"

        if cfg.get('use_ssl'):
            connection_string += "&ssl=true"

        print(f"MongoDB Connection: {connection_string}")
        print("Connection successful!")
        return connection_string


class RedisConnection(BaseDatabaseConnection):
    def connect(self):
        cfg = self.config
        connection_string = f"{cfg['host']}:{cfg['port']}/{cfg['database']}"

        print(f"Redis Connection: {connection_string}")
        print("Connection successful!")
        return connection_string


# ✅ Factory Class
class DatabaseFactory:
    """Factory to create database connection objects."""

    @staticmethod
    def create_connection(db_type, config):
        if db_type == 'mysql':
            return MySQLConnection(config)
        elif db_type == 'postgresql':
            return PostgreSQLConnection(config)
        elif db_type == 'mongodb':
            return MongoDBConnection(config)
        elif db_type == 'redis':
            return RedisConnection(config)
        else:
            raise ValueError(f"Unsupported database type: {db_type}")