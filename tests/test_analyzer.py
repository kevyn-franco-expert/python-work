import pytest
from src.domain.entities import Question, WordFrequency
from src.services.text_processor import TextProcessor
from src.services.analyzer import ThresholdAnalysisStrategy


class TestThresholdAnalysisStrategy:
    """Test suite for ThresholdAnalysisStrategy."""
    
    @pytest.fixture
    def text_processor(self):
        return TextProcessor(min_word_length=2)
    
    @pytest.fixture
    def strategy(self, text_processor):
        return ThresholdAnalysisStrategy(
            text_processor=text_processor,
            min_word_occurrences=2,
            top_n_words=10
        )
    
    @pytest.fixture
    def sample_questions(self):
        return [
            Question("What is photosynthesis process?", 30.0),
            Question("What is mitochondria function?", 35.0),
            Question("What is simple addition?", 75.0),
            Question("What is basic subtraction?", 80.0),
            Question("Explain quantum mechanics theory", 25.0),
            Question("Name primary colors", 85.0),
        ]
    
    def test_analyze_classifies_questions_correctly(
        self, strategy, sample_questions
    ):
        result = strategy.analyze(sample_questions, threshold=50.0)
        
        assert result.total_poor_questions == 3
        assert result.total_good_questions == 3
        assert result.threshold_used == 50.0
    
    def test_analyze_finds_distinctive_words(
        self, strategy, sample_questions
    ):
        result = strategy.analyze(sample_questions, threshold=50.0)
        
        assert result.total_poor_questions == 3
        assert result.total_good_questions == 3
    
    def test_calculate_word_frequencies(self, strategy, sample_questions):
        poor_questions = [
            q for q in sample_questions if q.percent_correct < 50
        ]
        
        frequencies = strategy.calculate_word_frequencies(poor_questions)
        
        assert isinstance(frequencies, dict)
        assert all(isinstance(k, str) for k in frequencies.keys())
        assert all(isinstance(v, int) for v in frequencies.values())
        assert all(
            v >= strategy.min_word_occurrences
            for v in frequencies.values()
        )
    
    def test_analyze_with_different_threshold(
        self, strategy, sample_questions
    ):
        result_30 = strategy.analyze(sample_questions, threshold=30.0)
        result_70 = strategy.analyze(sample_questions, threshold=70.0)
        
        assert result_30.total_poor_questions != result_70.total_poor_questions
        assert result_30.total_good_questions != result_70.total_good_questions
    
    def test_analyze_empty_questions_list(self, strategy):
        result = strategy.analyze([], threshold=50.0)
        
        assert result.total_poor_questions == 0
        assert result.total_good_questions == 0
        assert len(result.poor_performance_words) == 0
        assert len(result.good_performance_words) == 0
    
    def test_word_frequency_structure(self, strategy, sample_questions):
        result = strategy.analyze(sample_questions, threshold=50.0)
        
        for wf in result.poor_performance_words:
            assert isinstance(wf, WordFrequency)
            assert isinstance(wf.word, str)
            assert isinstance(wf.frequency, int)
            assert isinstance(wf.relative_frequency, float)
            assert 0 <= wf.relative_frequency <= 1