import argparse
import sys
import os

from utilities.bettafits_utility_rc import RC
from utilities.bettafits_utility_server_init import GetServerInstance
from utilities.bettafits_utility_rundata import CacheCLIArgs
from utilities.bettafits_utility_logger import GetLogger

# Logger utility
logger = GetLogger(__name__)

def ParseArgs() -> tuple[argparse.Namespace, argparse.ArgumentParser]:
    """This method will parse command-line arguments at runtime."""

    # create parser and extract arguments
    parser = argparse.ArgumentParser(description="Reads command-line arguments.")
    parser.add_argument("-p", "--port", dest="port", default=8080, type=int, help="Specifies port server will run on.")

    args = parser.parse_args()
    return args, parser

if __name__ == "__main__":
    """server entry point."""

    # Get command-line arguments
    logger.info(f"Parsing command-line arguments.")
    (args, parser) = ParseArgs()

    if not args:
        logger.error(f"Unable to parse command-line arguments. Exiting early.")
        sys.exit(1)

    # Cache command-line arguments
    CacheCLIArgs(args=args)
    logger.info(f"Command-line arguments have been cached.")

    # Create REST API
    app, rc = GetServerInstance()
    if rc == RC.OK:
        logger.info(f"Server instance has been created.")
    else:
        logger.error("Unable to create server instance, exiting early.")
        sys.exit(1)

    try:
        # Get server run options
        env_type      = str(os.getenv("ENV_TYPE", default="dev")).lower()
        is_debug_mode = (env_type == "dev")
        server_port   = int(os.getenv("SERVER_PORT", default=8080))
        logger.info(f"Server options have been extracted, Debug={is_debug_mode} Server_port={server_port}.")
        
        # Run server
        logger.info(f"Running server now.")
        app.run(host="0.0.0.0", debug=is_debug_mode, port=server_port)
    except Exception as e:
        logger.error(f"Exception occured while running server.")
        sys.exit(1)

    logger.info("Server is now closing.")