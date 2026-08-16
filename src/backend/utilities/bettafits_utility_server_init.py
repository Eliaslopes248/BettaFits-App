import sys
from pathlib import Path
from flask import Flask
from flask_cors import CORS


# add utilities module to file path
API_ROOT=Path(__file__).expanduser().resolve().parent
if API_ROOT not in sys.path:
    sys.path.insert(0, str(API_ROOT))

from .bettafits_utility_logger import GetLogger
from .bettafits_utility_rc import RC
from repositories.bettafits_repo import Repositories
from routes.bettafits_routes_init import init_routes_bp

# Logger Utility
logger = GetLogger(__name__)

# Default Rate limiter
RATE_LIMITER=100

def GetServerInstance() -> tuple[Flask, RC]:
    """This method will create a Flask app instance and add server configurations."""
    # Create Flask instance
    logger.info(f"Creating Flask server instance.")
    app = Flask(__name__)

    # Add middleware configuration to server
    rc = InitServerMiddleware(app)
    if rc != RC.OK:
        logger.error(f"Unable to add middleware configuration.")
        return None, RC.CONFIG_ERROR

    rc = AddRepositories(app)
    if rc != RC.OK:
        logger.error(f"Unable to add repositories.")
        return None, RC.CONFIG_ERROR

    # Add api route sub-modules
    rc = InitRouteBlueprints(app)
    if rc != RC.OK:
        logger.error(f"Unable to add sub-route blueprints.")
        return None, RC.CONFIG_ERROR
    return app, RC.OK

def AddRepositories(app: Flask) -> RC:
    """This method will add a repository container to the app instance."""
    # Get repository container
    try:
        logger.info(f"Attempting to create repository instance.")
        repository_container = Repositories()
    except Exception as e:
        logger.error(f"Error initializing repository container.")
        return RC.ERROR

    logger.info(f"Adding repositories to flask app instance.")
    # Add container to app instance
    app.repos = repository_container

    return RC.OK



def InitServerMiddleware(app: Flask) -> RC:
    """Adds middleware options to server instance."""
    # Add CORS policy to server
    cors_allow_list = ["http://localhost:8080", "https://localhost:8080", "http://167.82.4.223"]
    CORS(app, origins=cors_allow_list)

    # Add security headers to server
    #Talisman(app)

    # Add default rate limiting to server
    # limiter = Limiter(key_func=get_remote_address, default_limits=[f"{RATE_LIMITER} per minute"])
    # limiter.init_app(app)

    return RC.OK

def InitRouteBlueprints(app: Flask) -> RC:
    """This method will add sub-module blueprints."""
    app.register_blueprint(init_routes_bp)

    return RC.OK