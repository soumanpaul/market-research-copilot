"""Data access objects for database operations."""

from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session

from src.utils.logger import get_logger
from src.utils.exceptions import DataProcessingError
from src.models.database import ResearchSession, Conversation, MarketAnalysis, MarketData, CompetitorData

logger = get_logger(__name__)


class ResearchSessionRepository:
    """Repository for research session operations."""
    
    @staticmethod
    def create_session(
        session: Session,
        user_id: int,
        title: str,
        description: Optional[str] = None
    ) -> ResearchSession:
        """Create a new research session."""
        try:
            research_session = ResearchSession(
                user_id=user_id,
                title=title,
                description=description
            )
            session.add(research_session)
            session.commit()
            session.refresh(research_session)
            
            logger.info(f"Research session created: {research_session.id}")
            return research_session
            
        except Exception as e:
            logger.error(f"Error creating research session: {e}")
            session.rollback()
            raise DataProcessingError(f"Failed to create research session: {e}") from e
    
    @staticmethod
    def get_session(session: Session, session_id: int) -> Optional[ResearchSession]:
        """Get a research session by ID."""
        try:
            return session.query(ResearchSession).filter(ResearchSession.id == session_id).first()
        except Exception as e:
            logger.error(f"Error fetching research session: {e}")
            raise DataProcessingError(f"Failed to fetch research session: {e}") from e
    
    @staticmethod
    def get_user_sessions(session: Session, user_id: int, limit: int = 50) -> List[ResearchSession]:
        """Get all research sessions for a user."""
        try:
            return session.query(ResearchSession).filter(
                ResearchSession.user_id == user_id
            ).order_by(ResearchSession.created_at.desc()).limit(limit).all()
        except Exception as e:
            logger.error(f"Error fetching user sessions: {e}")
            raise DataProcessingError(f"Failed to fetch user sessions: {e}") from e
    
    @staticmethod
    def delete_session(session: Session, session_id: int) -> bool:
        """Delete a research session."""
        try:
            research_session = session.query(ResearchSession).filter(ResearchSession.id == session_id).first()
            if research_session:
                session.delete(research_session)
                session.commit()
                logger.info(f"Research session deleted: {session_id}")
                return True
            return False
        except Exception as e:
            logger.error(f"Error deleting research session: {e}")
            session.rollback()
            raise DataProcessingError(f"Failed to delete research session: {e}") from e


class ConversationRepository:
    """Repository for conversation operations."""
    
    @staticmethod
    def add_message(
        session: Session,
        session_id: int,
        role: str,
        content: str
    ) -> Conversation:
        """Add a message to a conversation."""
        try:
            conversation = Conversation(
                session_id=session_id,
                role=role,
                content=content
            )
            session.add(conversation)
            session.commit()
            session.refresh(conversation)
            
            logger.debug(f"Message added to session {session_id}: {role}")
            return conversation
            
        except Exception as e:
            logger.error(f"Error adding conversation message: {e}")
            session.rollback()
            raise DataProcessingError(f"Failed to add conversation message: {e}") from e
    
    @staticmethod
    def get_session_history(session: Session, session_id: int) -> List[Conversation]:
        """Get all messages in a session."""
        try:
            return session.query(Conversation).filter(
                Conversation.session_id == session_id
            ).order_by(Conversation.created_at.asc()).all()
        except Exception as e:
            logger.error(f"Error fetching conversation history: {e}")
            raise DataProcessingError(f"Failed to fetch conversation history: {e}") from e
    
    @staticmethod
    def get_latest_messages(session: Session, session_id: int, limit: int = 10) -> List[Conversation]:
        """Get latest messages in a session."""
        try:
            return session.query(Conversation).filter(
                Conversation.session_id == session_id
            ).order_by(Conversation.created_at.desc()).limit(limit).all()
        except Exception as e:
            logger.error(f"Error fetching latest messages: {e}")
            raise DataProcessingError(f"Failed to fetch latest messages: {e}") from e


class MarketAnalysisRepository:
    """Repository for market analysis operations."""
    
    @staticmethod
    def save_analysis(
        session: Session,
        user_id: int,
        market_name: str,
        analysis_type: str,
        result: str
    ) -> MarketAnalysis:
        """Save a market analysis result."""
        try:
            analysis = MarketAnalysis(
                user_id=user_id,
                market_name=market_name,
                analysis_type=analysis_type,
                result=result
            )
            session.add(analysis)
            session.commit()
            session.refresh(analysis)
            
            logger.info(f"Analysis saved: {market_name} ({analysis_type})")
            return analysis
            
        except Exception as e:
            logger.error(f"Error saving market analysis: {e}")
            session.rollback()
            raise DataProcessingError(f"Failed to save market analysis: {e}") from e
    
    @staticmethod
    def get_user_analyses(
        session: Session,
        user_id: int,
        market_name: Optional[str] = None,
        limit: int = 50
    ) -> List[MarketAnalysis]:
        """Get analyses for a user."""
        try:
            query = session.query(MarketAnalysis).filter(MarketAnalysis.user_id == user_id)
            
            if market_name:
                query = query.filter(MarketAnalysis.market_name == market_name)
            
            return query.order_by(MarketAnalysis.created_at.desc()).limit(limit).all()
            
        except Exception as e:
            logger.error(f"Error fetching user analyses: {e}")
            raise DataProcessingError(f"Failed to fetch user analyses: {e}") from e


class MarketDataRepository:
    """Repository for cached market data operations."""
    
    @staticmethod
    def save_market_data(
        session: Session,
        symbol: str,
        price: float,
        change: float,
        change_percent: str,
        volume: int
    ) -> MarketData:
        """Save or update market data."""
        try:
            market_data = session.query(MarketData).filter(MarketData.symbol == symbol).first()
            
            if market_data:
                market_data.price = price
                market_data.change = change
                market_data.change_percent = change_percent
                market_data.volume = volume
                market_data.last_updated = datetime.utcnow()
            else:
                market_data = MarketData(
                    symbol=symbol,
                    price=price,
                    change=change,
                    change_percent=change_percent,
                    volume=volume
                )
                session.add(market_data)
            
            session.commit()
            session.refresh(market_data)
            
            logger.debug(f"Market data saved: {symbol}")
            return market_data
            
        except Exception as e:
            logger.error(f"Error saving market data: {e}")
            session.rollback()
            raise DataProcessingError(f"Failed to save market data: {e}") from e
    
    @staticmethod
    def get_market_data(session: Session, symbol: str) -> Optional[MarketData]:
        """Get cached market data."""
        try:
            return session.query(MarketData).filter(MarketData.symbol == symbol).first()
        except Exception as e:
            logger.error(f"Error fetching market data: {e}")
            raise DataProcessingError(f"Failed to fetch market data: {e}") from e
    
    @staticmethod
    def get_all_market_data(session: Session, limit: int = 100) -> List[MarketData]:
        """Get all cached market data."""
        try:
            return session.query(MarketData).order_by(
                MarketData.last_updated.desc()
            ).limit(limit).all()
        except Exception as e:
            logger.error(f"Error fetching all market data: {e}")
            raise DataProcessingError(f"Failed to fetch market data: {e}") from e


class CompetitorDataRepository:
    """Repository for competitor data operations."""
    
    @staticmethod
    def save_competitor_data(
        session: Session,
        company_name: str,
        market: str,
        website: Optional[str] = None,
        market_share: Optional[float] = None,
        products: Optional[str] = None
    ) -> CompetitorData:
        """Save or update competitor data."""
        try:
            competitor = session.query(CompetitorData).filter(
                (CompetitorData.company_name == company_name) &
                (CompetitorData.market == market)
            ).first()
            
            if competitor:
                competitor.website = website
                competitor.market_share = market_share
                competitor.products = products
                competitor.last_scraped = datetime.utcnow()
            else:
                competitor = CompetitorData(
                    company_name=company_name,
                    market=market,
                    website=website,
                    market_share=market_share,
                    products=products
                )
                session.add(competitor)
            
            session.commit()
            session.refresh(competitor)
            
            logger.debug(f"Competitor data saved: {company_name}")
            return competitor
            
        except Exception as e:
            logger.error(f"Error saving competitor data: {e}")
            session.rollback()
            raise DataProcessingError(f"Failed to save competitor data: {e}") from e
    
    @staticmethod
    def get_market_competitors(session: Session, market: str) -> List[CompetitorData]:
        """Get all competitors in a market."""
        try:
            return session.query(CompetitorData).filter(
                CompetitorData.market == market
            ).order_by(CompetitorData.last_scraped.desc()).all()
        except Exception as e:
            logger.error(f"Error fetching competitors: {e}")
            raise DataProcessingError(f"Failed to fetch competitors: {e}") from e
