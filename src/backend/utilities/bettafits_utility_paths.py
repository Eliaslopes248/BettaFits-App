from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class RuntimePaths:
    """Class of paths that the server will use."""

    # Docker Paths
    container_root: Path

    # logging paths
    logging_directory: Path
    server_log_file: Path

def GetDefaultPaths() -> RuntimePaths:
    """This method will create a data class of default paths"""

    # Docker
    container_root      = Path("/app")

    # Logs
    logging_directory   = Path("/logs")
    server_log_file     = logging_directory / "server.log"

    # return RuntimePaths object
    return RuntimePaths(
        container_root=container_root,
        logging_directory=logging_directory,
        server_log_file=server_log_file
    )
