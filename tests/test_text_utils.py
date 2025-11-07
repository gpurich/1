"""
Tests for the text_utils module.
"""

import pytest
from text_utils import TextProcessor


class TestTextProcessor:
    """Test cases for TextProcessor class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.processor = TextProcessor()
    
    def test_count_words_basic(self):
        """Test basic word counting functionality."""
        text = "Hello world this is a test"
        assert self.processor.count_words(text) == 6
    
    def test_count_words_empty(self):
        """Test word counting with empty string."""
        assert self.processor.count_words("") == 0
        assert self.processor.count_words(None) == 0
    
    def test_count_words_extra_spaces(self):
        """Test word counting with extra spaces."""
        text = "  Hello   world  this   is  a   test  "
        assert self.processor.count_words(text) == 6
    
    def test_get_stats_basic(self):
        """Test basic text statistics."""
        text = "Hello world! This is a test."
        stats = self.processor.get_stats(text)
        
        assert stats['words'] == 6
        assert stats['characters'] == 28
        assert stats['sentences'] == 2
        assert stats['lines'] == 1
    
    def test_get_stats_multiline(self):
        """Test statistics with multiline text."""
        text = "Line one.\n\nLine two.\nLine three."
        stats = self.processor.get_stats(text)
        
        assert stats['lines'] == 4
        assert stats['paragraphs'] == 2
    
    def test_clean_text(self):
        """Test text cleaning functionality."""
        text = "  Hello    world!!!   This  is   messy.  "
        cleaned = self.processor.clean_text(text)
        expected = "Hello world! This is messy."
        assert cleaned == expected
    
    def test_to_title_case(self):
        """Test title case conversion."""
        text = "hello world this is a test"
        result = self.processor.to_title_case(text)
        assert result == "Hello World This Is A Test"
    
    def test_to_sentence_case(self):
        """Test sentence case conversion."""
        text = "hello world this is a test"
        result = self.processor.to_sentence_case(text)
        assert result == "Hello world this is a test"
    
    def test_extract_emails(self):
        """Test email extraction."""
        text = "Contact us at support@example.com or admin@test.org for help."
        emails = self.processor.extract_emails(text)
        assert len(emails) == 2
        assert "support@example.com" in emails
        assert "admin@test.org" in emails
    
    def test_extract_emails_no_emails(self):
        """Test email extraction with no emails."""
        text = "This text has no email addresses."
        emails = self.processor.extract_emails(text)
        assert len(emails) == 0
    
    def test_edge_cases(self):
        """Test edge cases with None and non-string inputs."""
        assert self.processor.count_words(None) == 0
        assert self.processor.clean_text(None) == ""
        assert self.processor.to_title_case(None) == ""
        assert self.processor.extract_emails(None) == []
