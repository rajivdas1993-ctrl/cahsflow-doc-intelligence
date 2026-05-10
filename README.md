# Financial Document Intelligence Extraction System

A production-ready Python application for extracting structured financial data from documents using Azure Document Intelligence and Claude AI.

## Features

- **Intelligent Document Processing**: Uses Azure Document Intelligence to extract text from various document formats
- **AI-Powered Parsing**: Leverages Claude AI for intelligent extraction of financial metrics
- **Structured Output**: Converts extracted data to JSON and pandas DataFrame
- **Batch Processing**: Process multiple documents efficiently
- **Error Handling**: Comprehensive logging and error management
- **Production Ready**: Includes CI/CD workflows, environment management, and deployment configs

## Extracted Fields

- Capital Call Amount
- Distribution Amount
- Fund Name
- Date/Effective Date
- Document Type
- Investor Name
- Fund Vintage
- Commitment Amount
- Percentage Called
- NAV per Unit
- Internal Rate of Return (IRR)
- Return Multiple (MOIC)

## Prerequisites

- Python 3.10+
- Azure Document Intelligence resource
- Claude API key from Anthropic
- pip or Poetry for dependency management

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd financial-doc-intelligence
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
```

Edit `.env` with your credentials:
```
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://<your-resource>.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=<your-key>
CLAUDE_API_KEY=<your-api-key>
```

## Usage

### Basic Usage

```python
from main import FinancialDocumentExtractor

# Initialize extractor
extractor = FinancialDocumentExtractor()

# Process single document
result = extractor.process_document("path/to/document.pdf")
print(result['parsed_data'])

# Process multiple documents
results = extractor.process_multiple_documents([
    "path/to/doc1.pdf",
    "path/to/doc2.pdf"
])

# Convert to DataFrame
df = extractor.convert_to_dataframe(results)
print(df)

# Save results
df.to_csv("results.csv", index=False)
```

### Command Line Usage

```bash
python main.py
```

## Configuration

### Custom Prompts

Edit `prompts.txt` to customize the extraction prompts used by Claude AI. The file contains:
- `SYSTEM_PROMPT`: System context for Claude
- `USER_PROMPT`: User instruction template
- `EXTRACTION_INSTRUCTIONS`: Specific extraction guidelines
- `ERROR_HANDLING`: Error response format

## Output

Results are saved in the `output/` directory:
- `extraction_results.json`: Raw extraction results
- `extraction_results.csv`: DataFrame exported as CSV

### JSON Output Example

```json
{
  "document_name": "capital_call_notice.pdf",
  "capital_call_amount": "$500,000",
  "distribution_amount": null,
  "fund_name": "XYZ Partners Fund IV",
  "date": "2024-05-15",
  "document_type": "Capital Call Notice"
}
```

### DataFrame Output

| document_name | capital_call_amount | distribution_amount | fund_name | date | document_type |
|---|---|---|---|---|---|
| capital_call_notice.pdf | $500,000 | null | XYZ Partners Fund IV | 2024-05-15 | Capital Call Notice |

## Deployment

### GitHub Actions CI/CD

The repository includes GitHub Actions workflows:
- **lint.yml**: Code quality checks
- **test.yml**: Unit tests
- **deploy.yml**: Deployment to Azure Container Registry

### Docker Deployment

```bash
docker build -t financial-doc-intelligence .
docker run -e AZURE_DOCUMENT_INTELLIGENCE_KEY=<key> -e CLAUDE_API_KEY=<key> financial-doc-intelligence
```

### Azure Container Instances

```bash
az container create \
  --resource-group <resource-group> \
  --name financial-doc-intelligence \
  --image <image-url> \
  --environment-variables AZURE_DOCUMENT_INTELLIGENCE_KEY=<key> CLAUDE_API_KEY=<key>
```

## Error Handling

The system includes comprehensive error handling:
- Connection errors to Azure/Claude APIs
- Invalid document formats
- JSON parsing failures
- Missing environment variables

All errors are logged with timestamps and context for debugging.

## Logging

Logging is configured to output to both console and files:
- Log level: Configurable via `LOG_LEVEL` environment variable
- Format: `timestamp - logger_name - level - message`
- Output: `logs/` directory

## Performance Considerations

- **Document Size**: Optimized for documents up to 200 MB
- **Batch Processing**: Process multiple documents concurrently using async support (future enhancement)
- **API Rate Limits**: Respects Azure and Claude API rate limits
- **Caching**: Consider implementing response caching for duplicate documents

## Security Best Practices

1. **Environment Variables**: Store sensitive credentials in `.env` file (never commit to git)
2. **API Keys**: Use managed identities when deployed on Azure
3. **CORS**: Configure appropriate CORS policies for web deployments
4. **Input Validation**: All inputs are validated before processing

## Troubleshooting

### Connection Errors

```
ValueError: Missing required environment variables
```
Solution: Ensure all environment variables in `.env` are correctly set.

### Azure Authentication Failed

```
ClientAuthenticationError: Invalid credentials
```
Solution: Verify Azure endpoint URL and API key in `.env`

### Claude API Errors

```
anthropic.AuthenticationError: Invalid API key
```
Solution: Verify Claude API key in `.env`

## Contributing

1. Create a feature branch
2. Make your changes
3. Ensure tests pass
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review GitHub Issues
3. Contact the development team

## Roadmap

- [ ] Async batch processing
- [ ] Web UI for document upload
- [ ] Real-time document processing API
- [ ] Advanced OCR for scanned documents
- [ ] Multi-language support
- [ ] Custom model training for domain-specific extraction
