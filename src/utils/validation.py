"""Input validation utilities."""

from typing import Any, Optional
from src.utils.exceptions import InvalidInputError, DataValidationError


def validate_non_empty_string(value: Any, field_name: str, max_length: Optional[int] = None) -> str:
    """Validate that a value is a non-empty string."""
    if not isinstance(value, str):
        raise InvalidInputError(f"{field_name} must be a string, got {type(value).__name__}")
    
    if not value.strip():
        raise InvalidInputError(f"{field_name} cannot be empty")
    
    if max_length and len(value) > max_length:
        raise InvalidInputError(f"{field_name} exceeds maximum length of {max_length}")
    
    return value.strip()


def validate_list(value: Any, field_name: str, item_type: Optional[type] = None, min_length: int = 0) -> list:
    """Validate that a value is a list of the correct type."""
    if not isinstance(value, list):
        raise InvalidInputError(f"{field_name} must be a list, got {type(value).__name__}")
    
    if len(value) < min_length:
        raise InvalidInputError(f"{field_name} must have at least {min_length} items")
    
    if item_type:
        for i, item in enumerate(value):
            if not isinstance(item, item_type):
                raise InvalidInputError(
                    f"{field_name}[{i}] must be {item_type.__name__}, got {type(item).__name__}"
                )
    
    return value


def validate_market_name(market: str) -> str:
    """Validate a market name."""
    market = validate_non_empty_string(market, "Market name", max_length=100)
    
    # Allow alphanumeric, spaces, hyphens, and ampersands
    invalid_chars = [c for c in market if not (c.isalnum() or c.isspace() or c in '-&')]
    if invalid_chars:
        raise InvalidInputError(f"Market name contains invalid characters: {set(invalid_chars)}")
    
    return market


def validate_company_name(company: str) -> str:
    """Validate a company name."""
    return validate_non_empty_string(company, "Company name", max_length=100)


def validate_api_response(response: dict, required_fields: list) -> dict:
    """Validate that API response contains required fields."""
    if not isinstance(response, dict):
        raise DataValidationError(f"Expected dict response, got {type(response).__name__}")
    
    missing_fields = [field for field in required_fields if field not in response]
    if missing_fields:
        raise DataValidationError(f"Response missing required fields: {missing_fields}")
    
    return response
