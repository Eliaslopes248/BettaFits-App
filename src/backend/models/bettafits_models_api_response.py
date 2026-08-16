import json

from dataclasses import asdict, dataclass
from typing import Any

class ResponseModel:
    def to_json(self) -> str:
        """Turns fields of this class into dict."""
        return json.dumps(asdict(self))

@dataclass(frozen=True)
class BasicHTTPResponse(ResponseModel):
    """Basic model of HTTP response."""
    status: int
    data:   Any
