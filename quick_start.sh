#!/bin/bash

# Financial Document Intelligence - Quick Start Guide

echo "🚀 Financial Document Intelligence - Quick Start Setup"
echo "========================================================"
echo ""

# Check Python version
echo "✓ Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "  Python version: $python_version"

# Create virtual environment
echo ""
echo "✓ Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "  Virtual environment created"
else
    echo "  Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "✓ Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "✓ Installing dependencies..."
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1
echo "  Dependencies installed successfully"

# Create .env file
echo ""
echo "✓ Setting up environment configuration..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "  .env file created from template"
    echo "  ⚠️  Please edit .env with your credentials:"
    echo "     - AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT"
    echo "     - AZURE_DOCUMENT_INTELLIGENCE_KEY"
    echo "     - CLAUDE_API_KEY"
else
    echo "  .env file already exists"
fi

# Create output directory
echo ""
echo "✓ Creating output directory..."
mkdir -p output
mkdir -p logs
echo "  Directories created"

# Display next steps
echo ""
echo "========================================================"
echo "✅ Setup Complete!"
echo "========================================================"
echo ""
echo "Next steps:"
echo ""
echo "1. Configure credentials in .env file:"
echo "   nano .env"
echo ""
echo "2. Test configuration:"
echo "   python -c \"from main import FinancialDocumentExtractor; print('✓ Configuration valid')\""
echo ""
echo "3. Run examples:"
echo "   python example_usage.py"
echo ""
echo "4. Process your documents:"
echo "   python main.py"
echo ""
echo "For more information, see README.md"
echo ""
