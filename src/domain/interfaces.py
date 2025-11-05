from abc import ABC, abstractmethod
from typing import List, Dict
from domain.entities import Question, AnalysisResult


class IQuestionRepository(ABC):
    """Interface for question data access."""
    
    @abstractmethod
    def load_questions(self, file_path: str) -> List[Question]:
        """Load questions from data source."""
        pass


class ITextProcessor(ABC):
    """Interface for text processing operations."""
    
    @abstractmethod
    def tokenize(self, text: str) -> List[str]:
        """Convert text into tokens."""
        pass
    
    @abstractmethod
    def clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        pass


class IAnalysisStrategy(ABC):
    """Interface for different analysis strategies."""
    
    @abstractmethod
    def analyze(
        self,
        questions: List[Question],
        threshold: float
    ) -> AnalysisResult:
        """Perform analysis on questions."""
        pass
    
    @abstractmethod
    def calculate_word_frequencies(
        self,
        questions: List[Question]
    ) -> Dict[str, int]:
        """Calculate word frequencies for a set of questions."""
        pass