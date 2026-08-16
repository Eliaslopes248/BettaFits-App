from ast import mod
import sys
from pathlib import Path
from datetime import date, datetime

# Add backend directory to script path
SCRIPT_PATH=Path(__file__).expanduser().resolve().parents[1]

if SCRIPT_PATH not in sys.path:
    sys.path.insert(0, str(SCRIPT_PATH))

from models.bettafits_models_user import UserModel
from utilities.bettafits_utility_rc import RC
from utilities.bettafits_utility_mysql import MySQLService
from utilities.bettafits_utility_logger import GetLogger

logger = GetLogger(__name__)

# Table columns this repository will use
USER_COLUMNS = """
    user_id,
    first_name,
    last_name,
    date_of_birth,
    username,
    password_hash,
    user_email,
    joined_at
"""

class UserRepository:
    """This class will have methods that interact with the database for users."""

    def __init__(self, database: MySQLService=None):
        self.database = database

    def Update(self, user_model: UserModel) -> RC:
        """This method will add a user to the database."""
    
    def Delete(self, user_model: UserModel) -> RC:
        """This method will add a user to the database."""
    
    def Create(self, user_model: UserModel) -> RC:
        """This method will add a user to the database."""
        # FIXME: Have logic to check for required fields and resolve defaults if needed
    
    def GetByEmail(self, email: str) -> tuple[list, RC]:
        """This method will fetch user(s) from database by a matching username."""
    
    def GetByUsername(self, username: str) -> tuple[list | None, RC]:
        """This method will fetch user(s) from database by a matching username."""

        # mysql commands
        sql_command = f"""
            SELECT {USER_COLUMNS} 
            FROM users
            WHERE username = %s
        """

        try:
            # execute query
            result = self.database.ExecuteQuery(
                query=sql_command, 
                params=(username,), 
                expects_return=True
            )

            if not result:
                logger.error(f"Invalid type was returned from query. {type(result)}.")
                return [], RC.BAD_FUNC_RETURN

            if len(result) == 0:
                logger.error(
                    f"Incorrect return tuple size for method ExecuteQuery. Len: {len(result)}."
                    )
                return None, RC.BAD_FUNC_RETURN

            rc = result[1]

            if rc != RC.OK:
                logger.error(f"Query result marked as failed. RC={rc.name}")

            # ensure correct return type
            if not result or not isinstance(result, tuple):
                logger.error(
                    f"Incorrect result type for query result GetByUsername. Expects tuple and got '{type(result)}'"
                    )
                return None, RC.WRONG_DATA_TYPE

            # create user models from rows
            query_data = result[0]
            
            if len(query_data) == 0:
                logger.debug(f"No data was retrieved from query.")
                return [], RC.OK

            models = []

            logger.debug(f"Converting data to user models.")
            for row in query_data:
                models.append(self.RowToUserModel(row))

            logger.debug(f"User models created successfully.")
            return models, RC.OK

        except Exception as e:
            logger.error(
                f"Error when executing query GetByUsername. {e}"
            )
            return None, RC.QUERY_ERROR

    def GetByID(self, id: str) -> tuple[UserModel | None, RC]:
        """This method will get a user from the database."""

        # mysql commands
        sql_command = f"""
            SELECT {USER_COLUMNS}  
            FROM users
            WHERE user_id = %s
            LIMIT 1
        """

        try:
            # execute query
            result = self.database.ExecuteQuery(
                query=sql_command, 
                params=(id,), 
                expects_return=True
            )

            if not isinstance(result, tuple):
                logger.warning(f"Invalid query output type. Expects a tuple.")
                return result, RC.OK


            # check return value
            if len(result) > 1:
                rc = result[1]

                if rc != RC.OK:
                    logger.info(f"Query did not return RC.OK.")
                    return None, RC.QUERY_ERROR

            # extract query response
            query_data = result[0][0]
            
            # create a UserModel from data
            user_object = self.RowToUserModel(query_data)

            return user_object, RC.OK
        except Exception as e:
            logger.info(f"Error making query to get user '{id}' from database. {e}.")
            return None, RC.QUERY_ERROR
        

    def RowToUserModel(self, row: tuple) -> UserModel | None:
        """This method will turn a row from a tuple to a UserModel object."""
        return UserModel(
            user_id=row[0],
            first_name=row[1],
            last_name=row[2],
            date_of_birth=row[3],
            username=row[4],
            password_hash=row[5],
            user_email=row[6],
            joined_at=row[7]
        )
        

if __name__ == "__main__":
    d = MySQLService()
    r = UserRepository(d)

    print()
    print()
    u, rc = r.GetByUsername("johnsmith")