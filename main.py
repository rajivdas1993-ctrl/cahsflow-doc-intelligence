"""
Financial Document Intelligence Extraction System
Integrates Azure Document Intelligence with Claude AI for intelligent document parsing.
"""

import os
import json
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any
import pandas as pd
from dotenv import load_dotenv

from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from azure.core.credentials import AzureKeyCredential
import anthropic

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class FinancialDocumentExtractor:
    """
    Extracts financial information from documents using Azure Document Intelligence
    and Claude AI for intelligent parsing.
    """

    def __init__(self):
        """Initialize Azure and Claude clients."""
        self.azure_endpoint = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT")
        self.azure_key = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY")
        self.claude_api_key = os.getenv("CLAUDE_API_KEY")

        if not all([self.azure_endpoint, self.azure_key, self.claude_api_key]):
            raise ValueError(
                "Missing required environment variables: "
                "AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT, "
                "AZURE_DOCUMENT_INTELLIGENCE_KEY, CLAUDE_API_KEY"
            )

        self.azure_client = DocumentIntelligenceClient(
            endpoint=self.azure_endpoint,
            credential=AzureKeyCredential(self.azure_key)
        )
        self.claude_client = anthropic.Anthropic(api_key=self.claude_api_key)

        # Load prompts from file
        self.prompts = self._load_prompts()

    def _load_prompts(self) -> Dict[str, str]:
        """Load prompts from prompts.txt file."""
        prompt_file = Path(__file__).parent / "prompts.txt"
        prompts = {}
        
        if prompt_file.exists():
            with open(prompt_file, 'r') as f:
                content = f.read()
                sections = content.split('---')
                for section in sections:
                    if ':' in section:
                        lines = section.strip().split('\n', 1)
                        if len(lines) == 2:
                            key, value = lines
                            prompts[key.strip()] = value.strip()
        
        return prompts

    def extract_text_from_document(self, document_path: str) -> str:
        """
        Extract text from document using Azure Document Intelligence.
        
        Args:
            document_path: Path to the document file
            
        Returns:
            Extracted text content
        """
        logger.info(f"Processing document: {document_path}")
        
        with open(document_path, "rb") as f:
            poller = self.azure_client.begin_analyze_document(
                "prebuilt-read",
                body=f
            )

        result = poller.result()
        
        # Extract all text content
        extracted_text = ""
        for page in result.pages:
            for line in page.lines:
                extracted_text += line.content + "\n"
        
        logger.info(f"Extracted {len(extracted_text)} characters from document")
        return extracted_text

    def parse_with_claude(self, text: str) -> Dict[str, Any]:
        """
        Parse extracted text using Claude AI with domain-specific prompt.
        
        Args:
            text: Extracted text content
            
        Returns:
            Parsed financial information as dictionary
        """
        logger.info("Parsing content with Claude AI")
        
        system_prompt = self.prompts.get(
            "SYSTEM_PROMPT",
            "You are a financial document analysis expert specializing in capital calls, "
            "distributions, and fund management documents."
        )
        
        user_prompt = self.prompts.get(
            "USER_PROMPT",
            """Extract the following information from the document:
1. Capital Call Amount
2. Distribution Amount
3. Fund Name
4. Date/Effective Date
5. Document Type
6. Any other relevant financial details

Return the information as a valid JSON object."""
        )
        
        try:
            message = self.claude_client.messages.create(
                model="claude-haiku-4-5",
                max_tokens=2000,
                system=system_prompt,
                messages=[
                    {
                        "role": "user",
                        "content": f"{user_prompt}\n\nDocument Content:\n{text}"
                    }
                ]
            )
            
            response_text = message.content[0].text
            
            # Extract JSON from response
            try:
                # Try to parse the entire response as JSON
                parsed_data = json.loads(response_text)
            except json.JSONDecodeError:
                # If that fails, try to find JSON object in the response
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    parsed_data = json.loads(json_match.group())
                else:
                    logger.warning("Could not extract JSON from Claude response")
                    parsed_data = {"raw_response": response_text}
            
            logger.info("Successfully parsed document with Claude")
            return parsed_data
            
        except Exception as e:
            logger.error(f"Error calling Claude API: {e}")
            raise

    def process_document(self, document_path: str) -> Dict[str, Any]:
        """
        Process a single document end-to-end.
        
        Args:
            document_path: Path to the document file
            
        Returns:
            Processed document data with extracted information
        """
        extracted_text = self.extract_text_from_document(document_path)
        parsed_data = self.parse_with_claude(extracted_text)
        
        return {
            "document_path": document_path,
            "extracted_text": extracted_text[:500],  # First 500 chars for reference
            "parsed_data": parsed_data,
            "document_name": Path(document_path).name
        }

    def process_multiple_documents(self, document_paths: List[str]) -> List[Dict[str, Any]]:
        """
        Process multiple documents.
        
        Args:
            document_paths: List of document paths
            
        Returns:
            List of processed document data
        """
        results = []
        for doc_path in document_paths:
            try:
                result = self.process_document(doc_path)
                results.append(result)
            except Exception as e:
                logger.error(f"Error processing {doc_path}: {e}")
                results.append({
                    "document_path": doc_path,
                    "error": str(e)
                })
        
        return results

    def convert_to_dataframe(self, results: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        Convert processed results to pandas DataFrame.
        
        Args:
            results: List of processed document data
            
        Returns:
            Pandas DataFrame with extracted information
        """
        data_for_df = []
        
        for result in results:
            if "error" in result:
                continue
                
            parsed = result.get("parsed_data", {})
            row = {
                "document_name": result.get("document_name"),
                "capital_call_amount": parsed.get("capital_call_amount") or parsed.get("capital_call"),
                "distribution_amount": parsed.get("distribution_amount") or parsed.get("distribution"),
                "fund_name": parsed.get("fund_name") or parsed.get("fund"),
                "date": parsed.get("date") or parsed.get("effective_date"),
                "document_type": parsed.get("document_type"),
                "raw_data": json.dumps(parsed)
            }
            data_for_df.append(row)
        
        df = pd.DataFrame(data_for_df)
        logger.info(f"Created DataFrame with {len(df)} rows")
        return df

    def save_results(self, results: List[Dict[str, Any]], output_dir: str = "output"):
        """
        Save results to JSON and CSV files.
        
        Args:
            results: List of processed document data
            output_dir: Output directory path
        """
        Path(output_dir).mkdir(exist_ok=True)
        
        # Save JSON
        json_file = Path(output_dir) / "extraction_results.json"
        with open(json_file, 'w') as f:
            json.dump(results, f, indent=2)
        logger.info(f"Saved results to {json_file}")
        
        # Save CSV
        df = self.convert_to_dataframe(results)
        csv_file = Path(output_dir) / "extraction_results.csv"
        df.to_csv(csv_file, index=False)
        logger.info(f"Saved DataFrame to {csv_file}")
        
        return df


def main():
    """Main execution function."""
    try:
        # Initialize extractor
        extractor = FinancialDocumentExtractor()
        
        # Example: Process documents (update with actual paths)
        sample_docs = Path(
            "/Users/rajivdas/Documents/Doc Intelligence/FINDocuments/lexpartners_capital_statements/"
        )
        sample_docs = list(sample_docs.glob("*.pdf"))
        sample_docs = [str(doc) for doc in sample_docs]
        print(f"Found {len(sample_docs)} documents for processing")

        if sample_docs:
            results = extractor.process_multiple_documents(sample_docs)
            df = extractor.save_results(results)
            print(df)
        else:
            logger.info("No documents provided for processing")
            
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        raise


if __name__ == "__main__":
    main()
