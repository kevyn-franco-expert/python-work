import re
from typing import List, Set
from domain.interfaces import ITextProcessor


class TextProcessor(ITextProcessor):
    """Handles text cleaning, normalization, and tokenization."""
    
    STOP_WORDS: Set[str] = {
        'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for',
        'from', 'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on',
        'that', 'the', 'to', 'was', 'will', 'with', 'this', 'but',
        'they', 'have', 'had', 'what', 'when', 'where', 'who', 'which',
        'why', 'how', 'all', 'each', 'every', 'both', 'few', 'more',
        'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only',
        'own', 'same', 'so', 'than', 'too', 'very', 'can', 'just',
        'should', 'now', 'or', 'if', 'do', 'does', 'did', 'been',
        'being', 'am', 'were', 'would', 'could', 'there', 'their',
        'them', 'then', 'these', 'those', 'i', 'you', 'your', 'we',
        'our', 'my', 'me', 'him', 'her', 'his', 'she', 'us'
    }
    
    def __init__(self, min_word_length: int = 2):
        self.min_word_length = min_word_length
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        if not text:
            return ""
        
        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()
    
    def tokenize(self, text: str) -> List[str]:
        """Convert text into meaningful tokens."""
        cleaned = self.clean_text(text)
        
        if not cleaned:
            return []
        
        words = cleaned.split()
        
        filtered_words = [
            word for word in words
            if (len(word) >= self.min_word_length and
                word not in self.STOP_WORDS and
                not word.isdigit())
        ]
        
        return filtered_words
    
    def get_stop_words(self) -> Set[str]:
        """Return the set of stop words."""
        return self.STOP_WORDS.copy()