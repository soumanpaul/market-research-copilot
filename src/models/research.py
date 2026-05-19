"""Research data models."""

from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class MarketData:
    """Market data model."""
    name: str
    description: str
    size: Optional[float] = None
    growth_rate: Optional[float] = None
    created_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()


@dataclass
class CompetitorData:
    """Competitor data model."""
    name: str
    market_share: Optional[float] = None
    products: List[str] = None
    strengths: List[str] = None
    weaknesses: List[str] = None
    
    def __post_init__(self):
        if self.products is None:
            self.products = []
        if self.strengths is None:
            self.strengths = []
        if self.weaknesses is None:
            self.weaknesses = []


@dataclass
class ResearchReport:
    """Research report model."""
    title: str
    market: str
    summary: str
    competitors: List[CompetitorData] = None
    created_at: datetime = None
    
    def __post_init__(self):
        if self.competitors is None:
            self.competitors = []
        if self.created_at is None:
            self.created_at = datetime.now()


@dataclass
class OpportunityScore:
    """Market opportunity scoring result."""
    market: str
    score: float
    rating: str
    drivers: List[str]
    risks: List[str]
    recommendation: str
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
