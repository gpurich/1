# Text Processing Utility

A simple Python utility for common text processing tasks.

## Features

- Word count analysis
- Text statistics (characters, lines, paragraphs)
- Case conversion utilities
- Basic text cleaning functions

## Usage

```python
from text_utils import TextProcessor

processor = TextProcessor()
text = "Hello, World! This is a sample text."

# Get word count
word_count = processor.count_words(text)
print(f"Word count: {word_count}")

# Get text statistics
stats = processor.get_stats(text)
print(f"Statistics: {stats}")

# Clean text
clean_text = processor.clean_text(text)
print(f"Clean text: {clean_text}")
```

## Installation

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
python -m pytest tests/
```
