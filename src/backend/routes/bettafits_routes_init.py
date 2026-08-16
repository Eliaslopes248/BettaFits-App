import sys
from flask import Blueprint
from pathlib import Path

# add utilities module to file path
API_ROOT=Path(__file__).expanduser().resolve().parent

if API_ROOT not in sys.path:
    sys.path.insert(0, str(API_ROOT))

from models.bettafits_models_api_response import BasicHTTPResponse
from utilities.bettafits_utility_logger import GetLogger

# Logger Utility
logger = GetLogger(__name__)

# Route sub-module
init_routes_bp = Blueprint(
    name="init_route_module",
    import_name=__name__,
    url_prefix="/v1"
)

@init_routes_bp.get("/")
def InitRoute():
    response = BasicHTTPResponse(status=200, data={"message" : "Api have been reached successfully."})
    return response.to_json()