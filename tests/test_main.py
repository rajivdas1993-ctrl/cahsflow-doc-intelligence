"""
Unit tests for Financial Document Extraction System
"""

import unittest
from unittest.mock import patch, MagicMock
import json
import tempfile
from pathlib import Path

from main import FinancialDocumentExtractor


class TestFinancialDocumentExtractor(unittest.TestCase):
    """Test cases for FinancialDocumentExtractor class"""

    def setUp(self):
        """Set up test fixtures"""
        self.mock_env = {
            'AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT': 'https://test.cognitiveservices.azure.com/',
            'AZURE_DOCUMENT_INTELLIGENCE_KEY': 'test-key',
            'CLAUDE_API_KEY': 'test-claude-key'
        }

    @patch.dict('os.environ', mock_env)
    @patch('main.DocumentIntelligenceClient')
    @patch('main.anthropic.Anthropic')
    def test_initialization(self, mock_claude, mock_azure):
        """Test extractor initialization"""
        extractor = FinancialDocumentExtractor()
        self.assertIsNotNone(extractor.azure_client)
        self.assertIsNotNone(extractor.claude_client)

    @patch.dict('os.environ', {})
    def test_initialization_missing_env_vars(self):
        """Test initialization fails with missing environment variables"""
        with self.assertRaises(ValueError):
            FinancialDocumentExtractor()

    @patch.dict('os.environ', mock_env)
    @patch('main.DocumentIntelligenceClient')
    @patch('main.anthropic.Anthropic')
    def test_load_prompts(self, mock_claude, mock_azure):
        """Test loading prompts from file"""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Create a temporary prompts file
            prompt_file = Path(tmpdir) / "prompts.txt"
            prompt_content = "SYSTEM_PROMPT:\nTest system prompt\n---\nUSER_PROMPT:\nTest user prompt"
            prompt_file.write_text(prompt_content)
            
            extractor = FinancialDocumentExtractor()
            prompts = extractor._load_prompts()
            self.assertIsInstance(prompts, dict)

    @patch.dict('os.environ', mock_env)
    @patch('main.DocumentIntelligenceClient')
    @patch('main.anthropic.Anthropic')
    def test_parse_with_claude(self, mock_claude, mock_azure):
        """Test parsing with Claude AI"""
        extractor = FinancialDocumentExtractor()
        
        # Mock Claude response
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text='{"capital_call_amount": "$500,000", "fund_name": "Test Fund"}')]
        extractor.claude_client.messages.create.return_value = mock_response
        
        result = extractor.parse_with_claude("Sample document text")
        self.assertIn("capital_call_amount", result)
        self.assertEqual(result["capital_call_amount"], "$500,000")

    def test_convert_to_dataframe(self):
        """Test converting results to DataFrame"""
        results = [
            {
                "document_name": "doc1.pdf",
                "parsed_data": {
                    "capital_call_amount": "$500,000",
                    "distribution_amount": None,
                    "fund_name": "Fund A",
                    "date": "2024-05-15"
                }
            }
        ]
        
        with patch.dict('os.environ', self.mock_env):
            with patch('main.DocumentIntelligenceClient'):
                with patch('main.anthropic.Anthropic'):
                    extractor = FinancialDocumentExtractor()
                    df = extractor.convert_to_dataframe(results)
                    
                    self.assertEqual(len(df), 1)
                    self.assertEqual(df.iloc[0]['fund_name'], "Fund A")

    def test_convert_to_dataframe_with_error(self):
        """Test DataFrame conversion with error results"""
        results = [
            {
                "document_path": "error_doc.pdf",
                "error": "Processing failed"
            }
        ]
        
        with patch.dict('os.environ', self.mock_env):
            with patch('main.DocumentIntelligenceClient'):
                with patch('main.anthropic.Anthropic'):
                    extractor = FinancialDocumentExtractor()
                    df = extractor.convert_to_dataframe(results)
                    self.assertEqual(len(df), 0)

    @patch.dict('os.environ', mock_env)
    @patch('main.DocumentIntelligenceClient')
    @patch('main.anthropic.Anthropic')
    def test_save_results(self, mock_claude, mock_azure):
        """Test saving results to files"""
        extractor = FinancialDocumentExtractor()
        
        results = [
            {
                "document_name": "test.pdf",
                "parsed_data": {"fund_name": "Test Fund"}
            }
        ]
        
        with tempfile.TemporaryDirectory() as tmpdir:
            extractor.save_results(results, tmpdir)
            
            json_file = Path(tmpdir) / "extraction_results.json"
            csv_file = Path(tmpdir) / "extraction_results.csv"
            
            self.assertTrue(json_file.exists())
            self.assertTrue(csv_file.exists())


if __name__ == '__main__':
    unittest.main()
