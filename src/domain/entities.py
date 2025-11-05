from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Question:
    """Immutable domain entity representing a quiz question."""
    
    text: str
    percent_correct: float
    
    def __post_init__(self):
        if not 0 <= self.percent_correct <= 100:
            raise ValueError(
                f"percent_correct must be between 0 and 100, "
                f"got {self.percent_correct}"
            )
        if not self.text or not self.text.strip():
            raise ValueError("Question text cannot be empty")
    
    def is_well_answered(self, threshold: float = 50.0) -> bool:
        """Determine if question is well-answered based on threshold."""
        return self.percent_correct > threshold
    
    def is_poorly_answered(self, threshold: float = 50.0) -> bool:
        """Determine if question is poorly-answered based on threshold."""
        return self.percent_correct < threshold


@dataclass(frozen=True)
class WordFrequency:
    """Represents word frequency data."""
    
    word: str
    frequency: int
    relative_frequency: float
    
    def __post_init__(self):
        if self.frequency < 0:
            raise ValueError("Frequency cannot be negative")
        if not 0 <= self.relative_frequency <= 1:
            raise ValueError("Relative frequency must be between 0 and 1")


@dataclass(frozen=True)
class AnalysisResult:
    """Results from word frequency analysis."""
    
    poor_performance_words: List[WordFrequency]
    good_performance_words: List[WordFrequency]
    total_poor_questions: int
    total_good_questions: int
    threshold_used: float
    
    def __post_init__(self):
        if self.total_poor_questions < 0 or self.total_good_questions < 0:
            raise ValueError("Question counts cannot be negative")