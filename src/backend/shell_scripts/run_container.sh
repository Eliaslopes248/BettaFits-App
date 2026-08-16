# LOGGING
INFO="[INFO]"
ERROR="[ERROR]"
WARN="[WARN]"

# RESOLVE PATHS
SCRIPT_DIR="$(cd -- $(dirname ${BASH_SOURCE[0]}) && pwd)"
BACKEND_DIR="$(cd -- $SCRIPT_DIR/.. && pwd)"

# DOCKER VARIABLES
IMAGE_NAME="bf:dev"
CONTAINER_NAME="bf-backend"

# RUN VARIABLES
DETATCH=""
OVERRIDE_EXISTING_CONTAINER=0
CONTAINER_RM=""
ENV_FILE_PATH=""
PORTS_PUBLISHED=0
PORT_MAPPING=""


status=$?

# ERROR MESSAGE OF INVALID ARGUMENT COUNT
invalid_arg_count() {
    local arg_name="$1"
    echo "$ERROR Invalid argument count, ${arg_name} requires a value."
}

run_docker_container() {
    # ENSURE DOCKER DEAMON IS RUNNING
    docker info > /dev/null

    if [[ "$status" -ne 0 ]]; then 
        echo "$ERROR Docker deamon is not running."
        echo "$ERROR Turn on Docker deamon, then re-run script."
        exit 1
    fi

    # ENSURE IMAGE EXISTS
    IMAGE_ID="$(docker images -q ${IMAGE_NAME})"

    if [[ "$status" -ne 0 || -n "$IMAGE_ID" ]]; then
        echo "$INFO Docker Image ID: $IMAGE_ID found."
    else
        echo "$ERROR Docker Image could not be found."
        exit 1
    fi

    # CHECK IF ITS CURRENTLY RUNNING
    if [[ -n "$(docker ps -a --filter "name=^${CONTAINER_NAME}$" --format '{{.Names}}')" ]]; then
        echo "$WARN Container already exists."

        # REMOVE EXISTING CONTAINER
        if [[ "$OVERRIDE_EXISTING_CONTAINER" -eq 1 ]]; then
            echo "$INFO Removing existing container."
            docker rm -f "$CONTAINER_NAME" 

            if [[ "$status" -ne 0 ]]; then
                echo "$ERROR Unable to delete existing container."
                exit 1
            fi
            echo "$INFO Container deleted successfully."
        else 
            echo "$ERROR Existing container not able to be overriden."
            echo "$ERROR Re-run script with \"-oc\" command-line argument passed."
            exit 1
        fi
    fi

    # RUN CONTAINER
    run_cmd=(docker run)

    # ADD COMAMND ARGS
    [[ -n "$CONTAINER_RM" ]] && run_cmd+=("$CONTAINER_RM")
    [[ -n "$DETATCH" ]] && run_cmd+=("$DETATCH")
    [[ -n "$ENV_FILE_PATH" ]] && run_cmd+=(--env-file "$ENV_FILE_PATH")
    [[ "$PORTS_PUBLISHED" -eq 1 ]] && run_cmd+=(-p "$PORT_MAPPING")

    run_cmd+=(--name "$CONTAINER_NAME" "$IMAGE_NAME")
    "${run_cmd[@]}"

}

# RESOLVE COMMAND-LINE ARGUMENTS
resolve_cli_args() {
    while [[ $# -gt 0 ]]; do 
        case "$1" in
            -d)
                # RUN CONTAINER IN DETATCH MODE
                DETATCH="-d"
                shift 1
                ;;
            -cn)
                # ENSURE VALUE IS PASSED
                if [[ -z "$2" ]]; then
                    invalid_arg_count "-cn"
                    exit 1
                fi
                CONTAINER_NAME="$2"
                shift 2
                ;;
            -i)
                # SET IMAGE NAME
                # ENSURE VALUE IS PASSED
                if [[ -z "$2" ]]; then
                    invalid_arg_count "-i"
                    exit 1
                fi
                IMAGE_NAME="$2"
                shift 2
                ;;
            -e)
                # SET ENV FILE
                # ENSURE VALUE IS PASSED
                if [[ -z "$2" ]]; then
                    invalid_arg_count "-e"
                    exit 1
                fi
                ENV_FILE_PATH="$2"
                shift 2
                ;;
            -r)
                # ADD --rm TO DELETE CONTAINER AFTER PROGRAM CLOSES
                DETATCH="--rm"
                shift 1
                ;;
            -oc)
                # DELETE EXISTING CONTAINER IF NAME IS ALREADY USED
                OVERRIDE_EXISTING_CONTAINER=1
                shift 1
                ;;
            -p)
                # PUBLISH PORT
                if [[ -z "$2" ]]; then
                    invalid_arg_count "-p"
                    exit 1
                fi

                # SET PORT PUBLISH FLAG
                PORTS_PUBLISHED=1
                PORT_MAPPING="$2"
                shift 2
        esac
    done
}

# RESOLVE ARGUMENTS
resolve_cli_args "$@"

# RUN DOCKER CONTAINER
run_docker_container






