"""
Example usage of the Financial Document Extraction System
"""

from main import FinancialDocumentExtractor
import json
from pathlib import Path


def example_1_process_single_document():
    """Example 1: Process a single document"""
    print("=" * 60)
    print("EXAMPLE 1: Processing Single Document")
    print("=" * 60)
    
    extractor = FinancialDocumentExtractor()
    
    # Process a single document
    document_path = "path/to/your/document.pdf"
    
    try:
        result = extractor.process_document(document_path)
        
        print("\nDocument Information:")
        print(f"Document: {result['document_name']}")
        print(f"\nExtracted Data:")
        print(json.dumps(result['parsed_data'], indent=2))
        
    except FileNotFoundError:
        print(f"Document not found: {document_path}")


def example_2_process_multiple_documents():
    """Example 2: Process multiple documents"""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Processing Multiple Documents")
    print("=" * 60)
    
    extractor = FinancialDocumentExtractor()
    
    # List of documents to process
    documents = [
        "path/to/document1.pdf",
        "path/to/document2.pdf",
        "path/to/document3.pdf",
    ]
    
    try:
        results = extractor.process_multiple_documents(documents)
        
        print(f"\nProcessed {len(results)} documents")
        for result in results:
            if 'error' not in result:
                print(f"\n✓ {result['document_name']}")
                print(f"  Fund: {result['parsed_data'].get('fund_name')}")
                print(f"  Capital Call: {result['parsed_data'].get('capital_call_amount')}")
            else:
                print(f"\n✗ {result['document_path']}: {result['error']}")
                
    except Exception as e:
        print(f"Error processing documents: {e}")


def example_3_export_to_dataframe():
    """Example 3: Export results to DataFrame"""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Exporting to DataFrame")
    print("=" * 60)
    
    extractor = FinancialDocumentExtractor()
    
    documents = [
        "path/to/document1.pdf",
        "path/to/document2.pdf",
    ]
    
    try:
        # Process documents
        results = extractor.process_multiple_documents(documents)
        
        # Convert to DataFrame
        df = extractor.convert_to_dataframe(results)
        
        print("\nExtraction Results (DataFrame):")
        print(df.to_string())
        
        # Export to CSV
        df.to_csv("extraction_results.csv", index=False)
        print("\n✓ Results exported to extraction_results.csv")
        
        # Basic statistics
        print(f"\nStatistics:")
        print(f"Total documents: {len(df)}")
        print(f"Columns: {', '.join(df.columns.tolist())}")
        
    except Exception as e:
        print(f"Error exporting to DataFrame: {e}")


def example_4_save_and_organize_results():
    """Example 4: Save and organize results"""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Saving Results")
    print("=" * 60)
    
    extractor = FinancialDocumentExtractor()
    
    documents = [
        "path/to/document1.pdf",
        "path/to/document2.pdf",
    ]
    
    try:
        # Process documents
        results = extractor.process_multiple_documents(documents)
        
        # Save results to output directory
        output_dir = "output"
        df = extractor.save_results(results, output_dir)
        
        print(f"\n✓ Results saved to {output_dir}/")
        print(f"  - extraction_results.json")
        print(f"  - extraction_results.csv")
        
        # Display summary
        print(f"\nSummary:")
        print(f"Total rows: {len(df)}")
        print(f"\nFirst few rows:")
        print(df.head(3).to_string())
        
    except Exception as e:
        print(f"Error saving results: {e}")


def example_5_custom_prompts():
    """Example 5: Working with custom prompts"""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Custom Prompts")
    print("=" * 60)
    
    extractor = FinancialDocumentExtractor()
    
    # Access loaded prompts
    print("\nLoaded Prompts:")
    for prompt_name in extractor.prompts.keys():
        print(f"  - {prompt_name}")
    
    # Display system prompt
    if "SYSTEM_PROMPT" in extractor.prompts:
        print(f"\nSYSTEM_PROMPT:")
        print(extractor.prompts["SYSTEM_PROMPT"][:200] + "...")


def example_6_error_handling():
    """Example 6: Error handling and validation"""
    print("\n" + "=" * 60)
    print("EXAMPLE 6: Error Handling")
    print("=" * 60)
    
    extractor = FinancialDocumentExtractor()
    
    # Example with non-existent document
    invalid_doc = "path/to/nonexistent.pdf"
    
    try:
        result = extractor.process_document(invalid_doc)
    except FileNotFoundError:
        print(f"✓ Correctly caught FileNotFoundError for: {invalid_doc}")
    except Exception as e:
        print(f"✓ Error caught: {type(e).__name__}: {e}")
    
    # Process multiple with some errors
    mixed_documents = [
        "path/to/valid.pdf",
        "path/to/invalid.pdf",
    ]
    
    results = extractor.process_multiple_documents(mixed_documents)
    
    print(f"\nProcessing mixed documents:")
    for result in results:
        if 'error' in result:
            print(f"  ✗ Error: {result.get('error')}")
        else:
            print(f"  ✓ Success: {result.get('document_name')}")


def main():
    """Run all examples"""
    print("\n" + "🚀 " * 20)
    print("Financial Document Intelligence - Usage Examples")
    print("🚀 " * 20)
    
    try:
        # Uncomment the examples you want to run:
        
        # example_1_process_single_document()
        # example_2_process_multiple_documents()
        # example_3_export_to_dataframe()
        # example_4_save_and_organize_results()
        # example_5_custom_prompts()
        # example_6_error_handling()
        
        print("\n" + "=" * 60)
        print("To run these examples:")
        print("1. Update document paths in the example functions")
        print("2. Uncomment the examples in main()")
        print("3. Run: python example_usage.py")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError in examples: {e}")


if __name__ == "__main__":
    main()
