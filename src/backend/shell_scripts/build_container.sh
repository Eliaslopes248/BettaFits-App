# LOGGING
INFO="[INFO]"
ERROR="[ERROR]"
WARN="[WARN]"

# RESOLVE PATHS
SCRIPT_DIR="$(cd -- $(dirname "${BASH_SOURCE[0]}") && pwd)"
BACKEND_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"

# DOCKER VARIABLES
CONTAINER_NAME="bf:dev"
BUILD_FILE="$BACKEND_DIR/docker/Dockerfile"

# RC VARIABLE
status=$?

override_container_name() {
    local cname="$1"
    CONTAINER_NAME="$cname"
    echo "$INFO Container Override: $cname."
}

build_container() {
    # ENSURE DOCKERFILE EXISTS
    if [ ! -f "$BUILD_FILE" ]; then
        echo "$ERROR Dockerfile doesnt exists at $BUILD_FILE."
        echo "$ERROR Exiting script."
        exit 1
    fi

    echo "$INFO Dockerfile has been found. Attempting to build."

    # BUILD CONTAINER
    docker build -f "$BUILD_FILE" -t "$CONTAINER_NAME" "$BACKEND_DIR" 

    # CHECK RETURN CODE
    if [[ $? -eq 0 ]]; then
        echo "$INFO Container has been built successfully."
    else
        echo "$ERROR" Container could not be built.
        exit 1
    fi

}

# EXTRACT CLI-ARGS PASSED TO SCRIPT
NUM_ARGS="$#"
i=0
while [[ $# -gt 0 ]]; do
    case "$1" in 
        "--cn" )
            # CONTAINER NAME
            if [[ -z "$2" ]]; then
                echo "Error: --cn requires a value"
                exit 1
            fi
            override_container_name "$2"
            shift 2
            ;;
        *)
            # default case
            ;;
    esac
done

echo "$INFO Building docker container."
build_container