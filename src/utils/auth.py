"""Authentication and authorization system."""

import secrets
import hashlib
from typing import Optional
from datetime import datetime
from sqlalchemy.orm import Session

from src.utils.logger import get_logger
from src.utils.exceptions import AuthenticationError, InvalidInputError
from src.utils.validation import validate_non_empty_string
from src.models.database import User, APILog

logger = get_logger(__name__)


class AuthenticationService:
    """Authentication service for API key management."""
    
    API_KEY_PREFIX = "mrco_"
    API_KEY_LENGTH = 32
    
    @staticmethod
    def generate_api_key() -> str:
        """Generate a new API key."""
        random_bytes = secrets.token_bytes(AuthenticationService.API_KEY_LENGTH)
        api_key = AuthenticationService.API_KEY_PREFIX + secrets.token_urlsafe(AuthenticationService.API_KEY_LENGTH)
        return api_key
    
    @staticmethod
    def hash_api_key(api_key: str) -> str:
        """Hash an API key for storage."""
        return hashlib.sha256(api_key.encode()).hexdigest()
    
    @staticmethod
    def create_user(
        session: Session,
        username: str,
        email: str
    ) -> User:
        """Create a new user with API key."""
        try:
            # Validate inputs
            username = validate_non_empty_string(username, "Username", max_length=100)
            email = validate_non_empty_string(email, "Email", max_length=255)
            
            # Check if user exists
            existing_user = session.query(User).filter(
                (User.username == username) | (User.email == email)
            ).first()
            
            if existing_user:
                raise AuthenticationError(f"User with username '{username}' or email '{email}' already exists")
            
            # Generate API key
            api_key = AuthenticationService.generate_api_key()
            
            # Create new user
            new_user = User(
                username=username,
                email=email,
                api_key=api_key,
                is_active=True
            )
            
            session.add(new_user)
            session.commit()
            session.refresh(new_user)
            
            logger.info(f"User created: {username} ({email})")
            
            return new_user
            
        except AuthenticationError:
            raise
        except InvalidInputError as e:
            logger.error(f"Invalid user input: {e}")
            raise AuthenticationError(f"Invalid user data: {e}") from e
        except Exception as e:
            logger.error(f"Error creating user: {e}", exc_info=True)
            session.rollback()
            raise AuthenticationError(f"Failed to create user: {e}") from e
    
    @staticmethod
    def authenticate_api_key(
        session: Session,
        api_key: str
    ) -> Optional[User]:
        """Authenticate using an API key."""
        try:
            api_key = validate_non_empty_string(api_key, "API Key")
            
            # Find user with matching API key
            user = session.query(User).filter(
                (User.api_key == api_key) & (User.is_active == True)
            ).first()
            
            if not user:
                logger.warning(f"Authentication failed: Invalid or inactive API key")
                raise AuthenticationError("Invalid or inactive API key")
            
            logger.debug(f"User authenticated: {user.username}")
            return user
            
        except InvalidInputError as e:
            logger.error(f"Invalid API key format: {e}")
            raise AuthenticationError(f"Invalid API key: {e}") from e
        except AuthenticationError:
            raise
        except Exception as e:
            logger.error(f"Error authenticating API key: {e}", exc_info=True)
            raise AuthenticationError(f"Authentication failed: {e}") from e
    
    @staticmethod
    def regenerate_api_key(
        session: Session,
        user_id: int
    ) -> str:
        """Regenerate API key for a user."""
        try:
            user = session.query(User).filter(User.id == user_id).first()
            
            if not user:
                raise AuthenticationError(f"User with id {user_id} not found")
            
            # Generate new API key
            new_api_key = AuthenticationService.generate_api_key()
            user.api_key = new_api_key
            user.updated_at = datetime.utcnow()
            
            session.commit()
            
            logger.info(f"API key regenerated for user: {user.username}")
            
            return new_api_key
            
        except AuthenticationError:
            raise
        except Exception as e:
            logger.error(f"Error regenerating API key: {e}", exc_info=True)
            session.rollback()
            raise AuthenticationError(f"Failed to regenerate API key: {e}") from e
    
    @staticmethod
    def deactivate_user(
        session: Session,
        user_id: int
    ) -> None:
        """Deactivate a user account."""
        try:
            user = session.query(User).filter(User.id == user_id).first()
            
            if not user:
                raise AuthenticationError(f"User with id {user_id} not found")
            
            user.is_active = False
            user.updated_at = datetime.utcnow()
            
            session.commit()
            
            logger.info(f"User deactivated: {user.username}")
            
        except AuthenticationError:
            raise
        except Exception as e:
            logger.error(f"Error deactivating user: {e}", exc_info=True)
            session.rollback()
            raise AuthenticationError(f"Failed to deactivate user: {e}") from e


class APIKeyValidator:
    """Middleware for API key validation."""
    
    def __init__(self, session: Session):
        """Initialize the validator."""
        self.session = session
    
    def validate_request(self, api_key: str) -> User:
        """Validate an incoming request with API key."""
        try:
            return AuthenticationService.authenticate_api_key(self.session, api_key)
        except AuthenticationError as e:
            logger.warning(f"Request authentication failed: {e}")
            raise


class AuditLogger:
    """Log API calls for audit trail."""
    
    @staticmethod
    def log_api_call(
        session: Session,
        user_id: Optional[int],
        endpoint: str,
        method: str,
        status_code: int,
        response_time_ms: int,
        error_message: Optional[str] = None
    ) -> None:
        """Log an API call."""
        try:
            log = APILog(
                user_id=user_id,
                endpoint=endpoint,
                method=method,
                status_code=status_code,
                response_time_ms=response_time_ms,
                error_message=error_message
            )
            
            session.add(log)
            session.commit()
            
        except Exception as e:
            logger.error(f"Error logging API call: {e}")
            session.rollback()
