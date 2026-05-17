#!/usr/bin/env python3
"""Data processor module for market research."""

import json
import logging
from typing import Dict, List, Any
from datetime import datetime

logger = logging.getLogger(__name__)


class DataProcessor:
    """Process and transform market research data."""
    
    def __init__(self):
        """Initialize the data processor."""
        self.processed_data = []
    
    def aggregate_market_data(self, data_sources: List[Dict]) -> Dict[str, Any]:
        """Aggregate data from multiple sources."""
        logger.info("Aggregating market data from sources")
        
        aggregated = {
            "timestamp": datetime.now().isoformat(),
            "sources": len(data_sources),
            "data": data_sources
        }
        
        return aggregated
    
    def normalize_competitor_data(self, competitors: List[Dict]) -> List[Dict]:
        """Normalize competitor data from different sources."""
        logger.info(f"Normalizing {len(competitors)} competitor records")
        
        normalized = []
        for competitor in competitors:
            norm_data = {
                "name": competitor.get("name", "Unknown"),
                "market_share": competitor.get("market_share"),
                "products": competitor.get("products", []),
                "normalized_at": datetime.now().isoformat()
            }
            normalized.append(norm_data)
        
        return normalized
    
    def export_to_json(self, data: Dict, filename: str) -> bool:
        """Export data to JSON file."""
        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2, default=str)
            logger.info(f"Data exported to {filename}")
            return True
        except Exception as e:
            logger.error(f"Error exporting data: {e}")
            return False
