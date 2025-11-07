#!/usr/bin/env python3
"""
Example usage of the TextProcessor utility.
"""

from text_utils import TextProcessor


def main():
    """Demonstrate the TextProcessor functionality."""
    processor = TextProcessor()
    
    # Sample text for demonstration
    sample_text = """
    Hello World!!! This is a sample text with multiple sentences.
    
    It has multiple paragraphs and some extra    spaces.
    
    Contact us at support@example.com or visit our website.
    You can also reach admin@company.org for technical issues.
    """
    
    print("=== Text Processing Utility Demo ===\n")
    
    print("Original text:")
    print(repr(sample_text))
    print()
    
    # Word count
    word_count = processor.count_words(sample_text)
    print(f"Word count: {word_count}")
    
    # Text statistics
    stats = processor.get_stats(sample_text)
    print("\nText Statistics:")
    for key, value in stats.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")
    
    # Clean text
    clean_text = processor.clean_text(sample_text)
    print(f"\nCleaned text: {repr(clean_text)}")
    
    # Case conversions
    print(f"\nTitle case: {processor.to_title_case(clean_text)}")
    print(f"Sentence case: {processor.to_sentence_case(clean_text)}")
    
    # Extract emails
    emails = processor.extract_emails(sample_text)
    print(f"\nExtracted emails: {emails}")


if __name__ == "__main__":
    main()
