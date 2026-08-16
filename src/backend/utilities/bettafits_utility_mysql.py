
import os
import sys
from pathlib import Path
from typing import Any


# add api root to path so imports resolve when run as a script
api_root = Path(__file__).resolve().parents[1]
if str(api_root) not in sys.path:
    sys.path.insert(0, str(api_root))

import mysql
import mysql.connector
import mysql.connector.pooling
from  mysql.connector.pooling import PooledMySQLConnection, MySQLConnectionPool
from utilities.bettafits_utility_logger import GetLogger
from utilities.bettafits_utility_rc import RC
from models.bettafits_models_user import UserModel


logger = GetLogger(__name__)

class DatabaseService:
    def __init__(self) -> None:
        pass

class MySQLService(DatabaseService):
    """This class is a MySQL service implementation"""

    pool_size:  int # size of connection pool
    pool_name:  int # name of connection pool
    host:       str # mysql server host
    user:       str # mysql server user
    password:   str # mysql server password
    database:   str # mysql database

    pool:       MySQLConnectionPool

    def __init__(
        self, 
        pool_name:  str=None,
        pool_size:  int=10, 
        host:       str=None,
        user:       str=None,
        password:   str=None,
        database:   str="bettafits"
        ) -> None:
        # Execute parent class constructor
        super().__init__()

        logger.info(f"Initializing MySQLClient...")
        logger.info(f"Loading MySQLClient credentials.")

        # Get connection credentials
        self.pool_size  = pool_size
        self.pool_name  = pool_name or "rest_api_pool"
        self.host       = host or os.getenv("MYSQL_HOST", None)
        self.user       = user or os.getenv("MYSQL_USER", None)
        self.password   = password or os.getenv("MYSQL_PASSWORD", None)
        self.database   = database or "bettafits"

        # Create connection pool
        self.pool = mysql.connector.pooling.MySQLConnectionPool(
            pool_size=self.pool_size,
            pool_name=self.pool_name,
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )

        logger.info(f"Connection pool created successfully.")
        

    def HealthCheck(self) -> RC:
        """This method will check if the connection is healthy."""
        try:
            connection = self.pool.get_connection()
            logger.info(f"Connection: {connection}")
            logger.info(f"MySQL server connection is healthy.")
            return RC.OK

        except Exception as e:
            logger.error(f"Unable to establish connection. {e}")
            return RC.MYSQL_CONNECTION_ERROR
        
    def GetConnection(self) -> PooledMySQLConnection:
        """This method will return a connection from pool."""
        try:
            connection = self.pool.get_connection()
            return connection
        except Exception as e:
            logger.error(f"Unable to get connection from server pool. {e}")
            return None
    
    def ExecuteQuery(self, query: str, params: tuple = None, expects_return: bool = True) -> tuple[Any, RC]:
        """This method will execute a string MySQL query."""
        
        # Get connection from pool
        connection: PooledMySQLConnection  = self.GetConnection()
        
        results = None
        cursor  = None

        try:
            cursor = connection.cursor()

            # Add params to query if given
            if params is not None:
                if not isinstance(params, tuple):
                    params = tuple(params)
                
                # Execute commands
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            # Get returned results from server
            if expects_return:
                results = cursor.fetchall()
            logger.info(f"MySQL command executed successfully.")
            
        except Exception as e:
            logger.error(f"Unable to execute MySQL commands. {e}")
            return None, RC.MYSQL_SERVER_ERROR
        finally:
            # Close pool connection
            if connection:
                connection.close()
            if cursor:
                cursor.close()
 
        return results, RC.OK

    def ExecuteMany(
        self,
        query: str,
        params: list[tuple],
    ) -> tuple[Any, RC]:
        """Execute a MySQL query with multiple sets of parameters."""

        # Nothing to execute
        if not params:
            return None, RC.OK

        # Get pool connection
        connection: PooledMySQLConnection = self.GetConnection()
        cursor = None

        try:
            cursor = connection.cursor()

            # Execute query for every parameter tuple
            cursor.executemany(query, params)

            # Commit INSERT / UPDATE / DELETE
            connection.commit()

            logger.info(f"MySQL command executed successfully for {len(params)} rows.")
            affected_rows = cursor.rowcount

            return affected_rows, RC.OK

        except Exception:
            connection.rollback()

            logger.exception("Unable to execute MySQL commands.")

            return None, RC.MYSQL_SERVER_ERROR

        finally:
            # close connection and cursor
            if cursor:
                cursor.close()

            if connection:
                connection.close()
