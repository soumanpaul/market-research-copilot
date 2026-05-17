"""MCP resource handlers."""

from typing import Any, Dict, List
from datetime import datetime


class ResourceHandler:
    """Handle MCP resources."""
    
    def __init__(self):
        """Initialize resource handler."""
        self.resources = {
            "market://data": {
                "name": "Market Data",
                "description": "Aggregated market data and analytics",
                "mimeType": "application/json"
            },
            "market://reports": {
                "name": "Research Reports",
                "description": "Generated market research reports",
                "mimeType": "application/json"
            }
        }
    
    def list_resources(self) -> List[Dict[str, Any]]:
        """List available resources."""
        return [
            {
                "uri": uri,
                "name": data["name"],
                "description": data["description"],
                "mimeType": data["mimeType"]
            }
            for uri, data in self.resources.items()
        ]
    
    def read_resource(self, uri: str) -> Dict[str, Any]:
        """Read resource content."""
        if uri == "market://data":
            return {
                "status": "ready",
                "timestamp": datetime.now().isoformat(),
                "data": []
            }
        elif uri == "market://reports":
            return {
                "status": "ready",
                "timestamp": datetime.now().isoformat(),
                "reports": []
            }
        else:
            raise ValueError(f"Resource {uri} not found")
