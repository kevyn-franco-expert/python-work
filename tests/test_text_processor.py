import pytest
from src.services.text_processor import TextProcessor


class TestTextProcessor:
    """Test suite for TextProcessor."""
    
    @pytest.fixture
    def processor(self):
        return TextProcessor(min_word_length=2)
    
    def test_clean_text_lowercase(self, processor):
        text = "Hello WORLD"
        result = processor.clean_text(text)
        assert result == "hello world"
    
    def test_clean_text_removes_punctuation(self, processor):
        text = "Hello, world! How are you?"
        result = processor.clean_text(text)
        assert result == "hello world how are you"
    
    def test_clean_text_normalizes_whitespace(self, processor):
        text = "Hello    world   test"
        result = processor.clean_text(text)
        assert result == "hello world test"
    
    def test_clean_text_empty_string(self, processor):
        result = processor.clean_text("")
        assert result == ""
    
    def test_tokenize_basic(self, processor):
        text = "The quick brown fox"
        result = processor.tokenize(text)
        assert "quick" in result
        assert "brown" in result
        assert "fox" in result
        assert "the" not in result
    
    def test_tokenize_removes_stop_words(self, processor):
        text = "This is a test with many stop words"
        result = processor.tokenize(text)
        assert "test" in result
        assert "many" in result
        assert "stop" in result
        assert "words" in result
        assert "this" not in result
        assert "is" not in result
        assert "a" not in result
        assert "with" not in result
    
    def test_tokenize_removes_short_words(self, processor):
        text = "I am a developer"
        result = processor.tokenize(text)
        assert "developer" in result
        assert "i" not in result
        assert "am" not in result
        assert "a" not in result
    
    def test_tokenize_removes_numbers(self, processor):
        text = "There are 123 items and 456 things"
        result = processor.tokenize(text)
        assert "items" in result
        assert "things" in result
        assert "123" not in result
        assert "456" not in result
    
    def test_tokenize_empty_string(self, processor):
        result = processor.tokenize("")
        assert result == []
    
    def test_tokenize_only_stop_words(self, processor):
        text = "the a an is are"
        result = processor.tokenize(text)
        assert result == []
    
    def test_get_stop_words(self, processor):
        stop_words = processor.get_stop_words()
        assert isinstance(stop_words, set)
        assert "the" in stop_words
        assert "is" in stop_words
        assert "and" in stop_words
