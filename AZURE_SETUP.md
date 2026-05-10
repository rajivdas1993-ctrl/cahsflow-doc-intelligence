# Azure Document Intelligence Setup Guide

## Prerequisites

- Active Azure subscription
- Azure CLI installed (`az --version`)
- Sufficient permissions to create resources

## Step 1: Create Azure Resource Group

```bash
# Set variables
RESOURCE_GROUP="doc-intelligence-rg"
LOCATION="eastus"  # or your preferred region

# Create resource group
az group create \
  --name $RESOURCE_GROUP \
  --location $LOCATION

echo "Resource group created: $RESOURCE_GROUP"
```

## Step 2: Create Document Intelligence Resource

```bash
RESOURCE_GROUP="doc-intelligence-rg"
DOCUMENT_INTELLIGENCE_RESOURCE="doc-intelligence"
SKU="S0"  # Standard tier

# Create Document Intelligence resource
az cognitiveservices account create \
  --name $DOCUMENT_INTELLIGENCE_RESOURCE \
  --resource-group $RESOURCE_GROUP \
  --kind DocumentIntelligence \
  --sku $SKU \
  --location $LOCATION

echo "Document Intelligence resource created: $DOCUMENT_INTELLIGENCE_RESOURCE"
```

## Step 3: Get Resource Keys and Endpoint

```bash
# Get endpoint
ENDPOINT=$(az cognitiveservices account show \
  --name $DOCUMENT_INTELLIGENCE_RESOURCE \
  --resource-group $RESOURCE_GROUP \
  --query properties.endpoint \
  --output tsv)

# Get API key
API_KEY=$(az cognitiveservices account keys list \
  --name $DOCUMENT_INTELLIGENCE_RESOURCE \
  --resource-group $RESOURCE_GROUP \
  --query key1 \
  --output tsv)

# Display credentials
echo "AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=$ENDPOINT"
echo "AZURE_DOCUMENT_INTELLIGENCE_KEY=$API_KEY"
```

## Step 4: Create Storage Account (Optional)

For processing larger document batches:

```bash
STORAGE_ACCOUNT="docintelligencesa"
CONTAINER_NAME="documents"

# Create storage account
az storage account create \
  --name $STORAGE_ACCOUNT \
  --resource-group $RESOURCE_GROUP \
  --location $LOCATION \
  --sku Standard_LRS

# Create container
az storage container create \
  --account-name $STORAGE_ACCOUNT \
  --name $CONTAINER_NAME

# Get storage key
STORAGE_KEY=$(az storage account keys list \
  --account-name $STORAGE_ACCOUNT \
  --resource-group $RESOURCE_GROUP \
  --query [0].value \
  --output tsv)

echo "Storage account created: $STORAGE_ACCOUNT"
echo "Storage key: $STORAGE_KEY"
```

## Step 5: Configure .env File

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your credentials
# Add the values from Steps 3-4
```

Contents of `.env`:
```
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://<resource-name>.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=<api-key>
CLAUDE_API_KEY=<your-claude-api-key>
```

## Step 6: Test Configuration

```bash
# Run the test script
python -c "
import os
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv('AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT')
key = os.getenv('AZURE_DOCUMENT_INTELLIGENCE_KEY')

if endpoint and key:
    print('✓ Configuration is valid')
    print(f'  Endpoint: {endpoint}')
else:
    print('✗ Configuration missing')
"
```

## Available Document Formats

Document Intelligence supports:
- PDF
- JPEG/JPG
- PNG
- BMP
- TIFF
- DOCX
- XLSX
- PPTX

## API Pricing

### Document Intelligence (prebuilt models)
- **Free tier**: 100 pages/month (API calls only)
- **Pay-as-you-go**: $2 per 1,000 pages

### Document Intelligence (custom models)
- **Training**: $0.10 per document
- **Inference**: $2 per 1,000 pages

## Rate Limits

- Free tier: 1 request per second (RPS)
- Standard tier: 10 requests per second (RPS)

For higher volumes, contact Azure support.

## Troubleshooting

### Issue: "Authentication failed"

```bash
# Verify credentials
az cognitiveservices account show \
  --name $DOCUMENT_INTELLIGENCE_RESOURCE \
  --resource-group $RESOURCE_GROUP
```

### Issue: "Resource not found"

```bash
# List available resources
az cognitiveservices account list \
  --resource-group $RESOURCE_GROUP
```

### Issue: "Quota exceeded"

- Check your tier pricing
- Upgrade to higher tier if needed
- Submit quota increase request in Azure Portal

## Cleanup

To delete resources and stop incurring charges:

```bash
# Delete resource group (deletes all resources)
az group delete \
  --name $RESOURCE_GROUP \
  --yes
```

## Additional Resources

- [Document Intelligence Documentation](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/)
- [API Reference](https://westus2.dev.cognitive.microsoft.com/docs/services/form-recognizer-api-2023-07-31/operations/AnalyzeDocument)
- [Supported Models](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/models/latest-models)
