# Contributing to Financial Document Intelligence

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on what's best for the project
- Be patient with others

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/financial-doc-intelligence.git`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Set up development environment: `bash quick_start.sh`

## Development Workflow

### 1. Make Your Changes

```bash
# Ensure you're on your feature branch
git checkout feature/your-feature-name

# Make your code changes
# Write tests for new functionality
# Update documentation as needed
```

### 2. Code Quality

```bash
# Run linting
make lint

# Format code
make format

# Run tests
make test

# Check coverage
# Coverage report generated in htmlcov/
```

### 3. Commit and Push

```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "feat: add new extraction field for bank details"

# Push to your fork
git push origin feature/your-feature-name
```

### 4. Submit Pull Request

1. Navigate to the original repository
2. Click "New Pull Request"
3. Select your fork and branch
4. Fill in the PR template
5. Describe your changes clearly
6. Reference any related issues

## Commit Message Convention

Format: `<type>: <subject>`

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code formatting (no logic changes)
- `refactor`: Code restructuring
- `test`: Adding or updating tests
- `chore`: Build, dependency updates
- `perf`: Performance improvements

Examples:
```
feat: add support for custom extraction prompts
fix: resolve incorrect date parsing for European formats
docs: update Azure setup guide with new screenshots
test: add unit tests for DataFrame conversion
```

## Adding New Features

### Adding New Extraction Fields

1. Update **USER_PROMPT** in `prompts.txt`
2. Add field to the extraction fields list (1-12 numbering)
3. Add example to JSON format section
4. Update `main.py` `convert_to_dataframe()` to handle new field
5. Add tests in `tests/test_main.py`
6. Update `README.md` with new field

### Adding New Prompts

1. Add section to `prompts.txt` separated by `---`
2. Format: `PROMPT_NAME:\nPrompt content here`
3. Load in `_load_prompts()` method
4. Use in appropriate extraction methods
5. Document in `PROMPTS_EXPLAINED.txt`

### Adding New Document Formats

1. Update `DEPLOYMENT_GUIDE.md` supported formats
2. Test with Azure Document Intelligence
3. Add test cases if new validation needed
4. Update error handling if required

## Testing

### Unit Tests

```bash
# Run all tests
make test

# Run specific test file
pytest tests/test_main.py -v

# Run specific test
pytest tests/test_main.py::TestFinancialDocumentExtractor::test_initialization -v

# Run with coverage
pytest --cov=. --cov-report=html
```

### Test Coverage

Target: >80% code coverage
- View report: `open htmlcov/index.html`

### Writing Tests

```python
def test_new_feature(self):
    """Test description"""
    with patch.dict('os.environ', self.mock_env):
        with patch('main.DocumentIntelligenceClient'):
            # Test code here
            self.assertEqual(result, expected)
```

## Documentation

### Update Requirements

- Documentation must be updated for any code changes
- Examples should be runnable
- Include code snippets for new features
- Update TABLE OF CONTENTS if adding sections

### Files to Update

- `README.md` - User-facing features
- `DEPLOYMENT_GUIDE.md` - Deployment changes
- `PROMPTS_EXPLAINED.txt` - Prompt changes
- `PROJECT_STRUCTURE.md` - Structure changes
- `AZURE_SETUP.md` - Azure-specific changes

## Performance Guidelines

- Extraction should complete within 5 seconds per document
- Memory usage should stay under 500MB for typical operations
- No breaking changes to existing APIs
- Maintain backward compatibility when possible

## Security

- Never commit secrets or API keys
- Use environment variables for sensitive data
- Review `.env` and `.gitignore` before committing
- Report security issues privately to maintainers
- Use HTTPS for all external connections

## Running Locally Before Submission

```bash
# Complete checklist
make clean              # Remove artifacts
make dev                # Install dev dependencies
make format             # Format code
make lint               # Check quality
make test               # Run tests
python example_usage.py # Test examples
```

All should pass before submitting PR.

## Common Issues

### Python Version
- Required: Python 3.10+
- Tested on: 3.10, 3.11
- Issue: Use `python3` not `python` on macOS

### Virtual Environment
- Always activate before work: `source venv/bin/activate`
- Reinstall after pulling: `pip install -r requirements.txt`

### Tests Failing
1. Check `.env` is configured correctly
2. Verify mock objects are set up
3. Check Python version: `python --version`

### Import Errors
1. Ensure virtual environment is activated
2. Run `pip install -r requirements.txt`
3. Check PYTHONPATH: `echo $PYTHONPATH`

## Review Process

PRs will be reviewed based on:
- Code quality (passes lint/format/test)
- Functionality (does what it claims)
- Documentation (clear and complete)
- Tests (adequate coverage)
- Compliance (follows guidelines)

Typical review time: 2-7 days

## After Merge

- Your contribution will be in the next release
- Updates will be mentioned in CHANGELOG
- Contributors are credited in README

## Questions?

- Check existing issues/discussions
- Create a new discussion for questions
- Ask in comments on PRs/issues

## Resources

- [Python PEP 8 Style Guide](https://pep8.org/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [Commit Message Best Practices](https://cbea.ms/git-commit/)
- [Semantic Versioning](https://semver.org/)

Thank you for contributing! 🎉
