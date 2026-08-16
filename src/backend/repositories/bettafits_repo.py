import sys
from pathlib import Path

# Add backend directory to script path
SCRIPT_PATH=Path(__file__).expanduser().resolve().parent

if SCRIPT_PATH not in sys.path:
    sys.path.insert(0, str(SCRIPT_PATH))

from utilities.bettafits_utility_logger import GetLogger
from utilities.bettafits_utility_rc import RC
from repositories.bettafits_repo_user import UserRepository
from utilities.bettafits_utility_mysql import DatabaseService, MySQLService

logger = GetLogger(__name__)

class Repositories:
    """This class will be a container for all the repositories and inject the database service."""
    db: DatabaseService

    def __init__(self) -> None:
        try:
            self.db = MySQLService()
        except Exception as e:
            logger.error(f"Unable to create MySQLService. {e}")

        # Check database health
        if self.db.HealthCheck() != RC.OK:
            logger.error(f"Health check failed for database service.")
            logger.error(f"Exiting program.")
            sys.exit(1)

        # Add repositories here
        self.user_repo = UserRepository(database=self.db)
