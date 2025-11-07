"""
Text Processing Utility Module

A collection of useful text processing functions for common tasks.
"""

import re
from typing import Dict, Any


class TextProcessor:
    """A utility class for text processing operations."""
    
    def __init__(self):
        """Initialize the TextProcessor."""
        pass
    
    def count_words(self, text: str) -> int:
        """
        Count the number of words in the given text.
        
        Args:
            text (str): The input text to analyze
            
        Returns:
            int: Number of words in the text
        """
        if not text or not isinstance(text, str):
            return 0
        
        # Split by whitespace and filter out empty strings
        words = [word for word in text.split() if word.strip()]
        return len(words)
    
    def get_stats(self, text: str) -> Dict[str, Any]:
        """
        Get comprehensive statistics about the text.
        
        Args:
            text (str): The input text to analyze
            
        Returns:
            Dict[str, Any]: Dictionary containing various text statistics
        """
        if not text or not isinstance(text, str):
            return {
                'characters': 0,
                'characters_no_spaces': 0,
                'words': 0,
                'lines': 0,
                'paragraphs': 0,
                'sentences': 0
            }
        
        # Count characters
        char_count = len(text)
        char_no_spaces = len(text.replace(' ', ''))
        
        # Count words
        word_count = self.count_words(text)
        
        # Count lines
        line_count = len(text.split('\n'))
        
        # Count paragraphs (separated by double newlines)
        paragraph_count = len([p for p in text.split('\n\n') if p.strip()])
        
        # Count sentences (basic - split by . ! ?)
        sentence_count = len(re.findall(r'[.!?]+', text))
        
        return {
            'characters': char_count,
            'characters_no_spaces': char_no_spaces,
            'words': word_count,
            'lines': line_count,
            'paragraphs': paragraph_count,
            'sentences': sentence_count
        }
    
    def clean_text(self, text: str) -> str:
        """
        Clean text by removing extra whitespace and normalizing.
        
        Args:
            text (str): The input text to clean
            
        Returns:
            str: Cleaned text
        """
        if not text or not isinstance(text, str):
            return ""
        
        # Remove extra whitespace
        cleaned = re.sub(r'\s+', ' ', text.strip())
        
        # Remove multiple punctuation marks
        cleaned = re.sub(r'([.!?]){2,}', r'\1', cleaned)
        
        return cleaned
    
    def to_title_case(self, text: str) -> str:
        """
        Convert text to title case.
        
        Args:
            text (str): The input text
            
        Returns:
            str: Text in title case
        """
        if not text or not isinstance(text, str):
            return ""
        
        return text.title()
    
    def to_sentence_case(self, text: str) -> str:
        """
        Convert text to sentence case (first letter capitalized).
        
        Args:
            text (str): The input text
            
        Returns:
            str: Text in sentence case
        """
        if not text or not isinstance(text, str):
            return ""
        
        return text.capitalize()
    
    def extract_emails(self, text: str) -> list:
        """
        Extract email addresses from text.
        
        Args:
            text (str): The input text
            
        Returns:
            list: List of email addresses found
        """
        if not text or not isinstance(text, str):
            return []
        
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return re.findall(email_pattern, text)
