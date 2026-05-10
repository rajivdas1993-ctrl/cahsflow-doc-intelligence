# Project Structure

```
financial-doc-intelligence/
│
├── README.md                          # Main project documentation
├── LICENSE                            # MIT License
├── requirements.txt                   # Python dependencies (pip)
├── pyproject.toml                     # Poetry configuration and package metadata
├── Makefile                           # Development automation commands
│
├── .env.example                       # Environment variables template
├── .env                              # Environment variables (local, NOT in git)
├── .gitignore                        # Git ignore patterns
│
├── main.py                           # Core extraction engine
├── prompts.txt                       # Claude AI prompts (system, user, etc.)
├── example_usage.py                  # Usage examples and documentation
│
├── Dockerfile                        # Docker image configuration
├── docker-compose.yml                # Docker Compose setup
│
├── DEPLOYMENT_GUIDE.md              # Deployment instructions (local, Docker, Azure, K8s)
├── AZURE_SETUP.md                   # Azure resource setup guide
├── PROMPTS_EXPLAINED.txt            # Detailed prompt documentation
├── quick_start.sh                   # Quick setup script
│
├── .github/
│   └── workflows/
│       ├── lint.yml                 # Code quality checks (Black, isort, flake8, pylint)
│       ├── test.yml                 # Unit tests with coverage reporting
│       └── deploy.yml               # Build, push, and deploy workflow
│
├── tests/
│   ├── __init__.py                  # Test package initialization
│   └── test_main.py                 # Unit tests for main.py
│
├── output/                           # Results directory (generated)
│   ├── extraction_results.json       # Extraction results as JSON
│   └── extraction_results.csv        # Extraction results as CSV
│
├── logs/                            # Log files (generated)
│   └── application.log              # Application logs
│
└── documents/                       # Sample documents (optional)
    ├── capital_call.pdf
    └── distribution_notice.pdf
```

## File Descriptions

### Core Application Files

**main.py** (400+ lines)
- `FinancialDocumentExtractor` class - main extraction engine
- Azure Document Intelligence integration
- Claude AI integration
- DataFrame conversion
- Result persistence (JSON, CSV)

**prompts.txt**
- System prompt for Claude context
- User extraction prompt
- Extraction instructions
- Error handling format
- All prompts versioned and documented

**example_usage.py**
- 6 comprehensive usage examples
- Error handling demonstrations
- DataFrame operations
- Multi-document processing

### Configuration Files

**.env.example**
- Template for environment variables
- Instructions for each variable
- Example values

**.gitignore**
- Python artifacts (__pycache__, *.egg, etc.)
- IDE config (.vscode, .idea)
- Environment files (.env)
- Output directories (output/, logs/)
- OS files (.DS_Store)
- Sensitive data (credentials/)

**requirements.txt**
- Python package dependencies with versions
- Azure SDK: azure-ai-documentintelligence
- Claude SDK: anthropic
- Data processing: pandas
- Utilities: python-dotenv, requests, pydantic

**pyproject.toml**
- Poetry project metadata
- Dependency definitions
- Dev dependencies
- Tool configurations (Black, isort, pytest, pylint)

**Makefile**
- `make install` - Install dependencies
- `make dev` - Install with dev tools
- `make lint` - Run code quality checks
- `make format` - Auto-format code
- `make test` - Run tests with coverage
- `make run` - Run application
- `make docker-build` - Build Docker image
- `make docker-run` - Run Docker container

### Docker Files

**Dockerfile**
- Python 3.11 slim base image
- System dependencies
- Python dependency installation
- Health check configuration
- Default command setup

**docker-compose.yml**
- Service definition for financial-doc-intelligence
- Environment variables from .env
- Volume mounts (documents, output, logs)
- Network configuration

### GitHub Files

**.github/workflows/lint.yml**
- Triggers on push and pull requests
- Python 3.11 environment
- Black formatter check
- isort import check
- Flake8 linting
- Pylint code analysis

**.github/workflows/test.yml**
- Tests on Python 3.10 and 3.11
- pytest with coverage
- Codecov integration
- Test result reporting

**.github/workflows/deploy.yml**
- Build and push Docker image
- Container Registry authentication
- Metadata extraction
- Azure Container Instances deployment
- Environment secrets management

### Testing

**tests/test_main.py**
- `TestFinancialDocumentExtractor` - Main test class
- Initialization tests
- Environment variable validation
- Mock Azure/Claude clients
- DataFrame conversion tests
- Error handling scenarios
- File I/O tests

### Documentation

**README.md**
- Features overview
- Extracted fields list
- Installation steps
- Usage examples
- Configuration guide
- Output formats
- Deployment options
- Troubleshooting
- Contributing guidelines

**DEPLOYMENT_GUIDE.md**
- Local development setup
- Docker deployment
- Azure Container Instances
- Azure App Service
- GitHub Actions CI/CD
- Kubernetes deployment
- Monitoring and logging
- Scaling strategies
- Security best practices
- Rollback procedures

**AZURE_SETUP.md**
- Prerequisites
- Resource group creation
- Document Intelligence resource setup
- API key retrieval
- Storage account creation
- Environment configuration
- Configuration testing
- Supported document formats
- API pricing
- Rate limits
- Troubleshooting

**PROMPTS_EXPLAINED.txt** (2500+ words)
- System prompt explanation
- User prompt breakdown
- 12 extraction fields defined
- Example JSON output
- Extraction guidelines
- Error handling specifications
- Prompt engineering notes
- Customization options
- Performance metrics
- Best practices

**quick_start.sh**
- Automated setup script
- Python version check
- Virtual environment creation
- Dependency installation
- Environment file setup
- Output directory creation
- Next steps guidance

## Size Breakdown

- **main.py**: ~400 lines of production code
- **prompts.txt**: 8 prompt sections
- **tests/test_main.py**: ~150 lines of test code
- **Documentation**: 3000+ lines across 6 markdown files
- **GitHub Workflows**: 3 comprehensive CI/CD workflows
- **Configuration Files**: 7 config files

## Key Features

1. **Production Ready**: Error handling, logging, monitoring
2. **Well Documented**: 3000+ lines of documentation
3. **CI/CD Integrated**: GitHub Actions workflows
4. **Fully Containerized**: Docker and Docker Compose
5. **Cloud Ready**: Azure, Kubernetes deployment options
6. **Tested**: Unit tests with coverage reporting
7. **Code Quality**: Linting, formatting, static analysis
8. **Extensible**: Customizable prompts and extraction fields

## Getting Started

1. Read [README.md](README.md)
2. Run [quick_start.sh](quick_start.sh)
3. Configure [.env](.env) with your credentials
4. Review [PROMPTS_EXPLAINED.txt](PROMPTS_EXPLAINED.txt)
5. Check [example_usage.py](example_usage.py)

## Deployment Path

Local Dev → Docker → GitHub Actions → Azure Container Registry → Azure Container Instances

## Support Resources

- [Azure Document Intelligence Docs](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/)
- [Claude API Documentation](https://docs.anthropic.com/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
