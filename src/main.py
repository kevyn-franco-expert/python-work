import sys
from pathlib import Path

from repository.question_repository import JSONQuestionRepository
from services.text_processor import TextProcessor
from services.analyzer import ThresholdAnalysisStrategy
from domain.entities import AnalysisResult


class QuestionAnalyzer:
    """Main application orchestrator."""
    
    def __init__(
        self,
        repository: JSONQuestionRepository,
        strategy: ThresholdAnalysisStrategy
    ):
        self.repository = repository
        self.strategy = strategy
    
    def analyze_questions(
        self,
        file_path: str,
        threshold: float = 50.0
    ) -> AnalysisResult:
        """Execute the analysis workflow."""
        questions = self.repository.load_questions(file_path)
        
        if not questions:
            raise ValueError("No questions found in the data file")
        
        result = self.strategy.analyze(questions, threshold)
        
        return result
    
    def format_results(self, result: AnalysisResult) -> str:
        """Format analysis results for display."""
        output = []
        output.append("=" * 70)
        output.append("NEWSELA QUIZ QUESTION ANALYSIS RESULTS")
        output.append("=" * 70)
        output.append("")
        
        output.append("Analysis Configuration:")
        output.append(f"  Threshold: {result.threshold_used}%")
        output.append(
            f"  Poorly-answered questions: {result.total_poor_questions}"
        )
        output.append(
            f"  Well-answered questions: {result.total_good_questions}"
        )
        output.append("")
        
        output.append("-" * 70)
        output.append(
            "WORDS MORE FREQUENT IN POORLY-ANSWERED QUESTIONS "
            "(< 50% correct)"
        )
        output.append("-" * 70)
        output.append("")
        
        if result.poor_performance_words:
            output.append(
                f"{'Word':<20} {'Frequency':<12} {'Relative Freq':<15}"
            )
            output.append("-" * 70)
            for wf in result.poor_performance_words:
                output.append(
                    f"{wf.word:<20} {wf.frequency:<12} "
                    f"{wf.relative_frequency:.4f}"
                )
        else:
            output.append("No distinctive words found.")
        
        output.append("")
        output.append("-" * 70)
        output.append(
            "WORDS MORE FREQUENT IN WELL-ANSWERED QUESTIONS "
            "(> 50% correct)"
        )
        output.append("-" * 70)
        output.append("")
        
        if result.good_performance_words:
            output.append(
                f"{'Word':<20} {'Frequency':<12} {'Relative Freq':<15}"
            )
            output.append("-" * 70)
            for wf in result.good_performance_words:
                output.append(
                    f"{wf.word:<20} {wf.frequency:<12} "
                    f"{wf.relative_frequency:.4f}"
                )
        else:
            output.append("No distinctive words found.")
        
        output.append("")
        output.append("=" * 70)
        output.append("INTERPRETATION")
        output.append("=" * 70)
        output.append("")
        output.append(
            "The analysis identifies words that appear more frequently in "
            "one category"
        )
        output.append(
            "versus the other, helping understand patterns in question "
            "difficulty."
        )
        output.append("")
        output.append("Key insights:")
        output.append(
            "- Words in poorly-answered questions may indicate complex "
            "concepts"
        )
        output.append(
            "- Words in well-answered questions may indicate familiar "
            "topics"
        )
        output.append(
            "- Frequency ratios show relative distinctiveness of each word"
        )
        output.append("")
        
        return "\n".join(output)


def main():
    """Application entry point."""
    data_file = Path("data/questions.json")
    
    if not data_file.exists():
        print(f"Error: Data file not found at {data_file}")
        print("Please place your questions.json file in the data/ directory")
        sys.exit(1)
    
    try:
        repository = JSONQuestionRepository()
        text_processor = TextProcessor(min_word_length=2)
        strategy = ThresholdAnalysisStrategy(
            text_processor=text_processor,
            min_word_occurrences=3,
            top_n_words=20
        )
        
        analyzer = QuestionAnalyzer(repository, strategy)
        
        print("Loading and analyzing questions...")
        result = analyzer.analyze_questions(str(data_file))
        
        output = analyzer.format_results(result)
        print(output)
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()