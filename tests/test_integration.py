import pytest
import json
import tempfile
from pathlib import Path
from src.repository.question_repository import JSONQuestionRepository
from src.services.text_processor import TextProcessor
from src.services.analyzer import ThresholdAnalysisStrategy
from src.main import QuestionAnalyzer


class TestIntegration:
    """Integration tests for the complete analysis workflow."""
    
    @pytest.fixture
    def sample_data(self):
        return [
            {"text": "What is photosynthesis?", "percent_correct": 30.0},
            {"text": "What is mitochondria?", "percent_correct": 35.0},
            {"text": "What is addition?", "percent_correct": 75.0},
            {"text": "What is subtraction?", "percent_correct": 80.0},
            {"text": "Explain quantum mechanics", "percent_correct": 25.0},
            {"text": "Name primary colors", "percent_correct": 85.0},
        ]
    
    @pytest.fixture
    def temp_json_file(self, sample_data):
        with tempfile.NamedTemporaryFile(
            mode='w',
            suffix='.json',
            delete=False,
            encoding='utf-8'
        ) as f:
            json.dump(sample_data, f)
            temp_path = f.name
        
        yield temp_path
        
        Path(temp_path).unlink()
    
    def test_end_to_end_analysis(self, temp_json_file):
        repository = JSONQuestionRepository()
        text_processor = TextProcessor(min_word_length=2)
        strategy = ThresholdAnalysisStrategy(
            text_processor=text_processor,
            min_word_occurrences=1,
            top_n_words=10
        )
        
        analyzer = QuestionAnalyzer(repository, strategy)
        result = analyzer.analyze_questions(temp_json_file, threshold=50.0)
        
        assert result.total_poor_questions == 3
        assert result.total_good_questions == 3
        assert len(result.poor_performance_words) > 0
        assert len(result.good_performance_words) > 0
    
    def test_format_results(self, temp_json_file):
        repository = JSONQuestionRepository()
        text_processor = TextProcessor(min_word_length=2)
        strategy = ThresholdAnalysisStrategy(
            text_processor=text_processor,
            min_word_occurrences=1,
            top_n_words=10
        )
        
        analyzer = QuestionAnalyzer(repository, strategy)
        result = analyzer.analyze_questions(temp_json_file, threshold=50.0)
        output = analyzer.format_results(result)
        
        assert isinstance(output, str)
        assert "NEWSELA QUIZ QUESTION ANALYSIS RESULTS" in output
        assert "POORLY-ANSWERED QUESTIONS" in output
        assert "WELL-ANSWERED QUESTIONS" in output
        assert str(result.threshold_used) in output
    
    def test_invalid_file_path(self):
        repository = JSONQuestionRepository()
        text_processor = TextProcessor()
        strategy = ThresholdAnalysisStrategy(text_processor)
        analyzer = QuestionAnalyzer(repository, strategy)
        
        with pytest.raises(FileNotFoundError):
            analyzer.analyze_questions("nonexistent.json")
    
    def test_empty_questions_file(self):
        with tempfile.NamedTemporaryFile(
            mode='w',
            suffix='.json',
            delete=False,
            encoding='utf-8'
        ) as f:
            json.dump([], f)
            temp_path = f.name
        
        try:
            repository = JSONQuestionRepository()
            text_processor = TextProcessor()
            strategy = ThresholdAnalysisStrategy(text_processor)
            analyzer = QuestionAnalyzer(repository, strategy)
            
            with pytest.raises(ValueError, match="No questions found"):
                analyzer.analyze_questions(temp_path)
        finally:
            Path(temp_path).unlink()