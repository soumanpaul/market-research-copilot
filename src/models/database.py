"""Database models for Market Research Copilot."""

from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, DateTime, Text, Boolean, ForeignKey, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

Base = declarative_base()


class User(Base):
    """User model."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    api_key = Column(String(255), unique=True, nullable=False, index=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    research_sessions = relationship("ResearchSession", back_populates="user", cascade="all, delete-orphan")
    market_analyses = relationship("MarketAnalysis", back_populates="user", cascade="all, delete-orphan")


class ResearchSession(Base):
    """Research session model for storing conversation history."""
    __tablename__ = "research_sessions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="research_sessions")
    conversations = relationship("Conversation", back_populates="session", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<ResearchSession {self.id}: {self.title}>"


class Conversation(Base):
    """Conversation message model."""
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("research_sessions.id"), nullable=False, index=True)
    role = Column(String(50), nullable=False)  # "user" or "assistant"
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    session = relationship("ResearchSession", back_populates="conversations")
    
    def __repr__(self):
        return f"<Conversation {self.id}: {self.role}>"


class MarketAnalysis(Base):
    """Market analysis result model."""
    __tablename__ = "market_analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    market_name = Column(String(255), nullable=False, index=True)
    analysis_type = Column(String(100), nullable=False)  # "trend", "competitor", "sentiment", etc.
    result = Column(Text, nullable=False)  # JSON string of analysis results
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    user = relationship("User", back_populates="market_analyses")
    
    def __repr__(self):
        return f"<MarketAnalysis {self.id}: {self.market_name}>"


class MarketData(Base):
    """Cached market data model."""
    __tablename__ = "market_data"
    
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String(50), nullable=False, index=True, unique=True)
    price = Column(Float)
    change = Column(Float)
    change_percent = Column(String(50))
    volume = Column(Integer)
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f"<MarketData {self.symbol}: ${self.price}>"


class CompetitorData(Base):
    """Competitor information model."""
    __tablename__ = "competitor_data"
    
    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(255), nullable=False, index=True)
    market = Column(String(255), nullable=False, index=True)
    website = Column(String(500))
    market_share = Column(Float)
    products = Column(Text)  # JSON string of product list
    last_scraped = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f"<CompetitorData {self.company_name}>"


class APILog(Base):
    """API call log model."""
    __tablename__ = "api_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    endpoint = Column(String(255), nullable=False)
    method = Column(String(10), nullable=False)
    status_code = Column(Integer)
    response_time_ms = Column(Integer)
    error_message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f"<APILog {self.id}: {self.method} {self.endpoint}>"


class Database:
    """Database connection manager."""
    
    def __init__(self, database_url: str):
        """Initialize database connection."""
        self.engine = create_engine(
            database_url,
            connect_args={"check_same_thread": False} if "sqlite" in database_url else {},
            pool_pre_ping=True  # Verify connections before using them
        )
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
    
    def create_all(self):
        """Create all tables."""
        Base.metadata.create_all(bind=self.engine)
    
    def get_session(self):
        """Get a database session."""
        return self.SessionLocal()
    
    def close(self):
        """Close database connection."""
        self.engine.dispose()
