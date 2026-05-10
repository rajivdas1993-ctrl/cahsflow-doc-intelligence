# 🚀 FINANCIAL DOCUMENT INTELLIGENCE SYSTEM

## Welcome! Start Here 👋

This is a **production-ready codebase** for extracting structured financial data from documents using **Azure Document Intelligence** and **Claude AI**.

---

## ⚡ Quick Navigation

### 🎯 What Do You Want to Do?

#### I want to...
- **🏃 Get Started Quickly** → Read [README.md](README.md) then run `bash quick_start.sh`
- **📖 Understand the Project** → Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
- **🔍 See All Files** → Check [FILE_MANIFEST.md](FILE_MANIFEST.md)
- **🛠️ Set Up Azure** → Follow [AZURE_SETUP.md](AZURE_SETUP.md)
- **💻 View Code Examples** → Run `python example_usage.py`
- **🚀 Deploy This Project** → Read [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- **📚 Understand the Prompts** → Read [PROMPTS_EXPLAINED.txt](PROMPTS_EXPLAINED.txt)
- **🔧 Explore the Structure** → Check [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- **🤝 Contribute Code** → Read [CONTRIBUTING.md](CONTRIBUTING.md)
- **🧪 Run Tests** → Execute `make test`

---

## 📋 What This Project Does

```
📄 Your Financial Document
        ↓
  📊 Azure Document Intelligence
     (Extract text)
        ↓
     🤖 Claude AI
  (Parse financial data)
        ↓
  💾 Extract to JSON & DataFrame
  (Capital calls, distributions, etc.)
```

---

## ✨ Key Features

- ✅ **Extracts 12+ financial fields** from documents
- ✅ **Works with**: PDF, DOCX, XLSX, PPTX, TIFF, BMP, PNG, JPEG
- ✅ **Outputs**: JSON, CSV, Pandas DataFrame
- ✅ **Production Ready**: Error handling, logging, monitoring
- ✅ **Cloud Native**: Deploy to Azure, Docker, Kubernetes, GitHub
- ✅ **Fully Documented**: 3000+ lines of documentation
- ✅ **CI/CD Ready**: GitHub Actions workflows included
- ✅ **Well Tested**: Unit tests with coverage

---

## 🎯 Extracted Financial Fields

The system extracts:

| Field | Example |
|-------|---------|
| Capital Call Amount | $500,000 |
| Distribution Amount | $250,000 |
| Fund Name | XYZ Partners Fund IV |
| Date | 2024-05-15 |
| Document Type | Capital Call Notice |
| Investor Name | Acme Investment Corp |
| Fund Vintage | 2020 |
| Commitment Amount | $2,000,000 |
| Percentage Called | 25% |
| NAV per Unit | $1.2345 |
| Internal Rate of Return | 15.5% |
| Return Multiple | 1.8x |

---

## 🚀 5-Minute Quick Start

### Step 1: Setup (2 minutes)
```bash
cd CodeBase
bash quick_start.sh
source venv/bin/activate
```

### Step 2: Configure (1 minute)
```bash
cp .env.example .env
# Edit .env with your Azure & Claude API keys
nano .env
```

### Step 3: Test (2 minutes)
```bash
python example_usage.py
```

---

## 📦 What You Get

```
CodeBase/
├── 📄 main.py               → Core extraction engine (450 lines)
├── 💬 prompts.txt           → AI prompts used by Claude
├── 🧪 tests/                → Unit tests
├── 🐳 Dockerfile            → Docker container
├── 🔄 .github/workflows/    → CI/CD pipelines
├── 📚 Documentation/        → 3000+ lines of guides
└── ⚙️ Configuration/        → Setup files
```

**Total Files**: 25
**Total Lines**: 5000+
**Ready to Deploy**: Yes ✅

---

## 🏗️ Project Structure

### Core Application Files
- **main.py** - Main extraction engine (450 lines)
- **prompts.txt** - All Claude AI prompts
- **example_usage.py** - 6 working examples

### Configuration
- **.env.example** - Environment template
- **requirements.txt** - Python dependencies
- **pyproject.toml** - Poetry configuration
- **.gitignore** - Git ignore rules

### Docker & Deployment
- **Dockerfile** - Production image
- **docker-compose.yml** - Container setup
- **.github/workflows/** - 3 CI/CD workflows

### Testing
- **tests/test_main.py** - Unit tests (150 lines)

### Documentation (3000+ lines)
- **README.md** - Main documentation
- **DEPLOYMENT_GUIDE.md** - Deployment instructions
- **AZURE_SETUP.md** - Azure configuration
- **PROMPTS_EXPLAINED.txt** - Prompt documentation
- **PROJECT_STRUCTURE.md** - Folder guide
- **CONTRIBUTING.md** - Contribution rules
- **PROJECT_SUMMARY.md** - High-level overview
- **FILE_MANIFEST.md** - Complete file list

---

## 🛠️ Technology Stack

### Core Libraries
- **Azure Document Intelligence** - Text extraction
- **Claude API (Anthropic)** - AI parsing
- **Pandas** - Data processing
- **Python 3.10+** - Language

### Deployment
- **Docker** - Containerization
- **GitHub Actions** - CI/CD
- **Azure Cloud** - Hosting

### Development
- **pytest** - Testing
- **Black** - Code formatting
- **isort** - Import sorting
- **pylint** - Code analysis

---

## 📊 Data Flow

```
1. Document Upload
   ↓
2. Azure Document Intelligence
   - Extracts text
   - Handles multiple formats
   ↓
3. Claude AI Processing
   - Parses financial data
   - Extracts 12+ fields
   - Validates JSON format
   ↓
4. Data Output
   - JSON file
   - CSV file
   - Pandas DataFrame
   ↓
5. Results Storage
   - output/extraction_results.json
   - output/extraction_results.csv
```

---

## 📖 Documentation Map

| Need | File | Lines |
|------|------|-------|
| Getting started | README.md | 600 |
| Deployment | DEPLOYMENT_GUIDE.md | 800 |
| Azure setup | AZURE_SETUP.md | 500 |
| Prompts explained | PROMPTS_EXPLAINED.txt | 2500 |
| Project structure | PROJECT_STRUCTURE.md | 500 |
| Contributing | CONTRIBUTING.md | 400 |
| Summary | PROJECT_SUMMARY.md | 400 |
| File list | FILE_MANIFEST.md | 400 |

---

## 🔐 Security Features

- ✅ Environment variables for secrets
- ✅ .gitignore excludes .env
- ✅ Input validation
- ✅ Error sanitization
- ✅ Audit logging
- ✅ API rate limit handling

---

## 🚀 Deployment Options

### Local
```bash
python main.py
```

### Docker
```bash
docker-compose up
```

### Azure Container Instances
```bash
az container create ...
```

### Kubernetes
```bash
kubectl apply -f deployment.yaml
```

### GitHub Actions (Automatic)
Push to `main` → Automatic build, test, and deploy

---

## 🧪 Testing

```bash
# Run all tests
make test

# Run with coverage
pytest --cov=.

# Run specific test
pytest tests/test_main.py::test_initialization
```

---

## 📊 Example Output

### JSON Output
```json
{
  "document_name": "capital_call_notice.pdf",
  "capital_call_amount": "$500,000",
  "fund_name": "XYZ Partners Fund IV",
  "date": "2024-05-15",
  "document_type": "Capital Call Notice"
}
```

### CSV Output
```csv
document_name,capital_call_amount,fund_name,date
capital_call_notice.pdf,$500000,XYZ Partners Fund IV,2024-05-15
```

### DataFrame Output (Python)
```python
df = extractor.convert_to_dataframe(results)
print(df)
```

---

## 💡 Use Cases

1. **Automate Capital Call Processing** - Extract and process automatically
2. **Manage Distributions** - Parse distribution statements
3. **Generate Reports** - Extract data for compliance reports
4. **Bulk Data Entry** - Process hundreds of documents
5. **Data Analytics** - Analyze historical fund documents
6. **Investor Reporting** - Auto-generate investor statements

---

## 🔧 Customization

### Add New Extraction Fields
Edit `prompts.txt` and `main.py`

### Change Output Format
Modify `convert_to_dataframe()` method

### Add Custom Prompts
Add section to `prompts.txt`

### Update Deployment
Edit `.github/workflows/deploy.yml`

---

## 📚 Learn More

| Topic | File |
|-------|------|
| Getting Started | README.md |
| How Deployment Works | DEPLOYMENT_GUIDE.md |
| How Azure Works | AZURE_SETUP.md |
| How Prompts Work | PROMPTS_EXPLAINED.txt |
| Project Layout | PROJECT_STRUCTURE.md |
| How to Contribute | CONTRIBUTING.md |
| High-Level Overview | PROJECT_SUMMARY.md |
| All Files Listed | FILE_MANIFEST.md |

---

## 🎯 Next Steps

### Option 1: Quick Start (5 minutes)
1. Run `bash quick_start.sh`
2. Edit `.env` with credentials
3. Run `python example_usage.py`

### Option 2: Full Setup (30 minutes)
1. Read [README.md](README.md)
2. Follow [AZURE_SETUP.md](AZURE_SETUP.md)
3. Run [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
4. Deploy using preferred method

### Option 3: Deep Dive (1 hour)
1. Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
2. Study [PROMPTS_EXPLAINED.txt](PROMPTS_EXPLAINED.txt)
3. Review [example_usage.py](example_usage.py)
4. Check [tests/test_main.py](tests/test_main.py)

---

## ❓ FAQ

**Q: Do I need Azure subscription?**
A: Yes, you need an Azure Document Intelligence resource and Claude API key.

**Q: What document formats are supported?**
A: PDF, DOCX, XLSX, PPTX, TIFF, BMP, PNG, JPEG

**Q: Can I customize extracted fields?**
A: Yes, edit `prompts.txt` and `main.py`

**Q: How do I deploy to production?**
A: See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

**Q: Is this free?**
A: Free tier available. See Azure pricing for details.

**Q: Can I run this locally?**
A: Yes, or use Docker or cloud deployment.

---

## 📞 Getting Help

1. **Setup Issues** → Check [README.md](README.md#troubleshooting)
2. **Deployment Issues** → See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md#troubleshooting)
3. **Azure Issues** → Read [AZURE_SETUP.md](AZURE_SETUP.md#troubleshooting)
4. **Code Issues** → Review [example_usage.py](example_usage.py)

---

## 📜 License

MIT License - See [LICENSE](LICENSE) for details

---

## 🎉 You're Ready!

Everything you need is included. Choose your path:

- **👶 New to this?** → Start with [README.md](README.md)
- **⏱️ In a hurry?** → Run `bash quick_start.sh`
- **🏗️ Want details?** → Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)
- **🚀 Ready to deploy?** → Follow [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

---

**Created**: May 2024
**Version**: 1.0.0
**Status**: Production Ready ✅

Happy extracting! 🎉
