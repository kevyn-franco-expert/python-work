# Newsela Quiz Question Analysis

A scalable Python application for analyzing word frequency patterns in quiz questions based on student performance.

## Architecture

This solution follows Clean Architecture principles with clear separation of concerns:

- **Domain Layer**: Core business entities and interfaces
- **Service Layer**: Business logic and text processing
- **Repository Layer**: Data access abstraction
- **Application Layer**: Orchestration and use cases

### Design Patterns Used

- **Strategy Pattern**: Different analysis strategies (threshold-based, percentile-based)
- **Repository Pattern**: Abstraction over data access
- **Dependency Injection**: Loose coupling between components
- **Factory Pattern**: Creating analyzers with different configurations

## Project Structure

```
newsela-analysis/
├── src/
│   ├── domain/
│   │   ├── entities.py          # Core domain models
│   │   └── interfaces.py        # Abstract interfaces
│   ├── services/
│   │   ├── text_processor.py    # Text cleaning and tokenization
│   │   └── analyzer.py          # Analysis strategies
│   ├── repository/
│   │   └── question_repository.py  # Data access layer
│   └── main.py                  # Application entry point
├── tests/
│   ├── test_text_processor.py
│   ├── test_analyzer.py
│   └── test_integration.py
├── data/
│   └── questions.json           # Input data file
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Requirements

- Python 3.11+
- Dependencies listed in requirements.txt

## Installation

### Local Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run analysis
python3 src/main.py
```

### Docker Setup

```bash
# Build and run with Docker Compose
docker-compose up --build

# Or with Docker directly
docker build -t newsela-analysis .
docker run -v $(pwd)/data:/app/data newsela-analysis
```

## Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

## Usage

Place your `questions.json` file in the `data/` directory and run:

```bash
python src/main.py
```

The application will output:
- Words appearing more frequently in poorly-answered questions
- Words appearing more frequently in well-answered questions
- Statistical significance of findings

## Analysis Approach

### Methodology

1. **Data Loading**: Parse JSON file with UTF-8 encoding
2. **Text Processing**: 
   - Lowercase normalization
   - Punctuation removal
   - Stop word filtering
   - Tokenization
3. **Classification**: Questions categorized by performance threshold (default: 50%)
4. **Frequency Analysis**: Calculate word frequencies in each category
5. **Comparative Analysis**: Identify distinctive words using frequency ratios

### Key Decisions

- **Threshold**: 50% correct rate distinguishes poor vs. well-answered questions
- **Minimum Occurrences**: Words must appear at least 3 times to be considered
- **Stop Words**: Common English words filtered to focus on meaningful terms
- **Normalization**: Case-insensitive analysis for consistency

## Results Interpretation

The analysis identifies words that are statistically more prevalent in one category versus another, helping understand:
- Concepts students struggle with
- Question patterns associated with success
- Vocabulary complexity indicators

## Extensibility

The architecture supports easy extension:
- Add new analysis strategies by implementing `AnalysisStrategy`
- Customize text processing by extending `TextProcessor`
- Integrate different data sources via `QuestionRepository`