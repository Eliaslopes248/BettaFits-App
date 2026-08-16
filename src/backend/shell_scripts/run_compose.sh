
# GET ABSOLUTE SCRIPT PATH
SCRIPT_DIR="$(cd -- $(dirname "${BASH_SOURCE[0]}") && pwd)"
BACKEND_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"

# DOCKER DIRECTORY PATH
DOCKER_DIR="$BACKEND_DIR/docker"

# SCRIPT FLAGS
COMPOSE_FILE="$DOCKER_DIR/compose.dev.yml"

# BUILD FLAG
BUILD_FLAG=0

status=$?

# LOG LEVEL
INFO="[INFO]"
ERROR="[ERROR]"

log() {
    local level="$1"
    local msg="$2"
    echo "${level} ${msg}"
}

remove_container() {
    log "$INFO" "Removing exsiting container and volumes."
    docker compose -f "$COMPOSE_FILE" down -v

    if [[ "$status" -ne 0 ]]; then
        log "$ERROR" "Error trying to delete existing container and volume."
        exit 1
    fi

    log "$INFO" "Container + Volume removed successfully."
}

# PARSE ARGUMENTS
parse_args() {
    while [[ $# -gt 1 ]]; do
        case $1 in
            -p)
                log "$INFO" "Selecting production compose file."
                COMPOSE_FILE="$DOCKER_DIR/compose.prod.yml"
                shift 1
                ;;
            -d)
                log "$INFO" "Selecting developing compose file."
                COMPOSE_FILE="$DOCKER_DIR/dockercompose.dev.yml"
                shift 1
                ;;
            -b)
                log "$INFO" "Rebuilding container."
                BUILD_FLAG=1
                shift 1
                ;;
        esac
    done
}

remove_container
log "$INFO" Running docker container.
if [[ "$BUILD_FLAG" -eq 1 ]]; then
    docker compose -f "$COMPOSE_FILE" up --build
else
    docker compose -f "$COMPOSE_FILE" up
fi
