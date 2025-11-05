from typing import List, Dict
from collections import Counter
from domain.entities import Question, WordFrequency, AnalysisResult
from domain.interfaces import IAnalysisStrategy, ITextProcessor


class ThresholdAnalysisStrategy(IAnalysisStrategy):
    """Analyzes questions using a performance threshold."""
    
    def __init__(
        self,
        text_processor: ITextProcessor,
        min_word_occurrences: int = 3,
        top_n_words: int = 20
    ):
        self.text_processor = text_processor
        self.min_word_occurrences = min_word_occurrences
        self.top_n_words = top_n_words
    
    def analyze(
        self,
        questions: List[Question],
        threshold: float = 50.0
    ) -> AnalysisResult:
        """Perform threshold-based analysis."""
        poor_questions = [
            q for q in questions if q.is_poorly_answered(threshold)
        ]
        good_questions = [
            q for q in questions if q.is_well_answered(threshold)
        ]
        
        poor_freq = self.calculate_word_frequencies(poor_questions)
        good_freq = self.calculate_word_frequencies(good_questions)
        
        poor_distinctive = self._find_distinctive_words(
            poor_freq, good_freq, len(poor_questions)
        )
        good_distinctive = self._find_distinctive_words(
            good_freq, poor_freq, len(good_questions)
        )
        
        return AnalysisResult(
            poor_performance_words=poor_distinctive[:self.top_n_words],
            good_performance_words=good_distinctive[:self.top_n_words],
            total_poor_questions=len(poor_questions),
            total_good_questions=len(good_questions),
            threshold_used=threshold
        )
    
    def calculate_word_frequencies(
        self,
        questions: List[Question]
    ) -> Dict[str, int]:
        """Calculate word frequencies for questions."""
        word_counter = Counter()
        
        for question in questions:
            tokens = self.text_processor.tokenize(question.text)
            word_counter.update(tokens)
        
        return {
            word: count
            for word, count in word_counter.items()
            if count >= self.min_word_occurrences
        }
    
    def _find_distinctive_words(
        self,
        target_freq: Dict[str, int],
        comparison_freq: Dict[str, int],
        total_questions: int
    ) -> List[WordFrequency]:
        """Find words distinctive to target category."""
        if total_questions == 0:
            return []
        
        distinctive_words = []
        
        for word, count in target_freq.items():
            relative_freq = count / total_questions
            
            distinctive_words.append(
                WordFrequency(
                    word=word,
                    frequency=count,
                    relative_frequency=relative_freq
                )
            )
        
        distinctive_words.sort(
            key=lambda wf: (
                wf.frequency /
                (comparison_freq.get(wf.word, 0) + 1)
            ),
            reverse=True
        )
        
        return distinctive_words
    
    def _calculate_distinctiveness_ratio(
        self,
        target_count: int,
        comparison_count: int
    ) -> float:
        """Calculate how distinctive a word is."""
        return target_count / (comparison_count + 1)


class PercentileAnalysisStrategy(IAnalysisStrategy):
    """Analyzes questions using percentile-based classification."""
    
    def __init__(
        self,
        text_processor: ITextProcessor,
        min_word_occurrences: int = 3,
        top_n_words: int = 20,
        poor_percentile: float = 33.0,
        good_percentile: float = 67.0
    ):
        self.text_processor = text_processor
        self.min_word_occurrences = min_word_occurrences
        self.top_n_words = top_n_words
        self.poor_percentile = poor_percentile
        self.good_percentile = good_percentile
    
    def analyze(
        self,
        questions: List[Question],
        threshold: float = 50.0
    ) -> AnalysisResult:
        """Perform percentile-based analysis."""
        sorted_questions = sorted(
            questions, key=lambda q: q.percent_correct
        )
        
        poor_cutoff_idx = int(
            len(sorted_questions) * (self.poor_percentile / 100)
        )
        good_cutoff_idx = int(
            len(sorted_questions) * (self.good_percentile / 100)
        )
        
        poor_questions = sorted_questions[:poor_cutoff_idx]
        good_questions = sorted_questions[good_cutoff_idx:]
        
        poor_freq = self.calculate_word_frequencies(poor_questions)
        good_freq = self.calculate_word_frequencies(good_questions)
        
        threshold_strategy = ThresholdAnalysisStrategy(
            self.text_processor,
            self.min_word_occurrences,
            self.top_n_words
        )
        
        poor_distinctive = threshold_strategy._find_distinctive_words(
            poor_freq, good_freq, len(poor_questions)
        )
        good_distinctive = threshold_strategy._find_distinctive_words(
            good_freq, poor_freq, len(good_questions)
        )
        
        return AnalysisResult(
            poor_performance_words=poor_distinctive[:self.top_n_words],
            good_performance_words=good_distinctive[:self.top_n_words],
            total_poor_questions=len(poor_questions),
            total_good_questions=len(good_questions),
            threshold_used=threshold
        )
    
    def calculate_word_frequencies(
        self,
        questions: List[Question]
    ) -> Dict[str, int]:
        """Calculate word frequencies for questions."""
        word_counter = Counter()
        
        for question in questions:
            tokens = self.text_processor.tokenize(question.text)
            word_counter.update(tokens)
        
        return {
            word: count
            for word, count in word_counter.items()
            if count >= self.min_word_occurrences
        }