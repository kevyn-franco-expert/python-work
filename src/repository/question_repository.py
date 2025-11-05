import json
from typing import List
from domain.entities import Question
from domain.interfaces import IQuestionRepository


class JSONQuestionRepository(IQuestionRepository):
    """Repository for loading questions from JSON files."""
    
    def load_questions(self, file_path: str) -> List[Question]:
        """Load questions from a JSON file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
                
            if not isinstance(data, list):
                raise ValueError("JSON file must contain a list of questions")
            
            questions = []
            for idx, item in enumerate(data):
                try:
                    question = self._parse_question(item)
                    questions.append(question)
                except (KeyError, ValueError, TypeError) as e:
                    raise ValueError(
                        f"Invalid question format at index {idx}: {str(e)}"
                    )
            
            return questions
            
        except FileNotFoundError:
            raise FileNotFoundError(
                f"Question file not found: {file_path}"
            )
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON format: {str(e)}")
    
    def _parse_question(self, data: dict) -> Question:
        """Parse a question from dictionary data."""
        if not isinstance(data, dict):
            raise TypeError("Question data must be a dictionary")
        
        text = data.get('text')
        percent_correct = data.get('percent_correct')
        
        if text is None:
            raise KeyError("Missing required field: 'text'")
        if percent_correct is None:
            raise KeyError("Missing required field: 'percent_correct'")
        
        if not isinstance(text, str):
            raise TypeError("Field 'text' must be a string")
        if not isinstance(percent_correct, (int, float)):
            raise TypeError(
                "Field 'percent_correct' must be a number"
            )
        
        return Question(text=text, percent_correct=float(percent_correct))