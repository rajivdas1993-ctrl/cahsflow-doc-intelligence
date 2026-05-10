# Deployment Guide

## Local Development

### Prerequisites
- Python 3.10 or higher
- Azure Document Intelligence resource
- Claude API key

### Setup Steps

1. **Clone repository**
```bash
git clone <repo-url>
cd financial-doc-intelligence
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate  # Windows
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your credentials
```

5. **Run application**
```bash
python main.py
```

## Docker Deployment

### Build Docker Image

```bash
docker build -t financial-doc-intelligence:latest .
```

### Run with Docker Compose

```bash
docker-compose up -d
```

### Run Individual Container

```bash
docker run -d \
  -e AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=<endpoint> \
  -e AZURE_DOCUMENT_INTELLIGENCE_KEY=<key> \
  -e CLAUDE_API_KEY=<key> \
  -v $(pwd)/documents:/app/documents \
  -v $(pwd)/output:/app/output \
  financial-doc-intelligence:latest
```

## Azure Deployment

### Prerequisites
- Azure Container Registry
- Azure Container Instances or App Service

### Option 1: Azure Container Instances (ACI)

```bash
# Set variables
RESOURCE_GROUP="myResourceGroup"
REGISTRY_NAME="myregistry"
IMAGE_NAME="financial-doc-intelligence"
CONTAINER_NAME="financial-doc-intelligence"

# Build and push to ACR
az acr build --registry $REGISTRY_NAME --image $IMAGE_NAME:latest .

# Create container instance
az container create \
  --resource-group $RESOURCE_GROUP \
  --name $CONTAINER_NAME \
  --image $REGISTRY_NAME.azurecr.io/$IMAGE_NAME:latest \
  --registry-login-server $REGISTRY_NAME.azurecr.io \
  --registry-username <username> \
  --registry-password <password> \
  --environment-variables \
    AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/" \
    AZURE_DOCUMENT_INTELLIGENCE_KEY="<key>" \
    CLAUDE_API_KEY="<key>"
```

### Option 2: Azure App Service

```bash
# Create App Service plan
az appservice plan create \
  --name myAppServicePlan \
  --resource-group $RESOURCE_GROUP \
  --sku B1 \
  --is-linux

# Create web app
az webapp create \
  --resource-group $RESOURCE_GROUP \
  --plan myAppServicePlan \
  --name financial-doc-intelligence \
  --deployment-container-image-name-user myregistry.azurecr.io/financial-doc-intelligence:latest

# Configure environment variables
az webapp config appsettings set \
  --name financial-doc-intelligence \
  --resource-group $RESOURCE_GROUP \
  --settings \
    AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT="<endpoint>" \
    AZURE_DOCUMENT_INTELLIGENCE_KEY="<key>" \
    CLAUDE_API_KEY="<key>"
```

## GitHub Actions Deployment

### Setup Secrets

Add these secrets to your GitHub repository:

1. `AZURE_CREDENTIALS` - Azure service principal credentials
2. `AZURE_RESOURCE_GROUP` - Target Azure resource group
3. `AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT` - Document Intelligence endpoint
4. `AZURE_DOCUMENT_INTELLIGENCE_KEY` - Document Intelligence key
5. `CLAUDE_API_KEY` - Claude API key

### Trigger Deployment

Push to `main` branch automatically triggers deployment:

```bash
git push origin main
```

The workflow will:
1. Run linting and tests
2. Build Docker image
3. Push to GitHub Container Registry
4. Deploy to Azure Container Instances

## Kubernetes Deployment

### Create Deployment Manifest

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: financial-doc-intelligence
spec:
  replicas: 3
  selector:
    matchLabels:
      app: financial-doc-intelligence
  template:
    metadata:
      labels:
        app: financial-doc-intelligence
    spec:
      containers:
      - name: financial-doc-intelligence
        image: ghcr.io/your-org/financial-doc-intelligence:latest
        ports:
        - containerPort: 8000
        env:
        - name: AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT
          valueFrom:
            secretKeyRef:
              name: azure-credentials
              key: endpoint
        - name: AZURE_DOCUMENT_INTELLIGENCE_KEY
          valueFrom:
            secretKeyRef:
              name: azure-credentials
              key: key
        - name: CLAUDE_API_KEY
          valueFrom:
            secretKeyRef:
              name: claude-credentials
              key: api-key
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
```

### Deploy to Kubernetes

```bash
# Create secrets
kubectl create secret generic azure-credentials \
  --from-literal=endpoint='<endpoint>' \
  --from-literal=key='<key>'

kubectl create secret generic claude-credentials \
  --from-literal=api-key='<key>'

# Deploy
kubectl apply -f deployment.yaml
```

## Monitoring

### Azure Monitor Integration

```bash
az container show \
  --resource-group $RESOURCE_GROUP \
  --name $CONTAINER_NAME \
  --query instanceView.state
```

### View Logs

```bash
# Docker
docker logs financial-doc-intelligence

# Azure ACI
az container logs \
  --resource-group $RESOURCE_GROUP \
  --name $CONTAINER_NAME

# Kubernetes
kubectl logs deployment/financial-doc-intelligence
```

## Troubleshooting

### Connection Issues

Check endpoint and credentials:
```bash
# Test Azure connection
curl -X POST "https://<your-resource>.cognitiveservices.azure.com/documentintelligence/document-models/prebuilt-document/analyze?api-version=2024-02-29-preview" \
  -H "Ocp-Apim-Subscription-Key: <key>"
```

### Performance Issues

1. Check container resource limits
2. Monitor API rate limits
3. Review logs for slow operations
4. Consider caching responses

## Scaling

### Horizontal Scaling

For Kubernetes:
```bash
kubectl autoscale deployment financial-doc-intelligence \
  --min=2 \
  --max=10 \
  --cpu-percent=80
```

### Vertical Scaling

Update resource limits in deployment manifest or:
```bash
kubectl set resources deployment financial-doc-intelligence \
  --limits=cpu=1000m,memory=2Gi \
  --requests=cpu=500m,memory=1Gi
```

## Security Best Practices

1. **Use Managed Identities**: Eliminate credential storage
2. **Network Security**: Implement VPN/Private endpoints
3. **API Rate Limiting**: Implement circuit breakers
4. **Input Validation**: Validate all document inputs
5. **Audit Logging**: Enable Azure audit logs
6. **Encryption**: Use TLS for data in transit
7. **Secret Management**: Use Key Vault for sensitive data

## CI/CD Pipeline

The GitHub Actions pipeline:
1. Runs on push to main/develop
2. Lints code and runs tests
3. Builds Docker image
4. Pushes to container registry
5. Deploys to target environment

## Rollback Procedure

### Docker
```bash
docker pull financial-doc-intelligence:previous-tag
docker stop financial-doc-intelligence
docker run ... financial-doc-intelligence:previous-tag
```

### Kubernetes
```bash
kubectl rollout history deployment/financial-doc-intelligence
kubectl rollout undo deployment/financial-doc-intelligence --to-revision=2
```

## Support and Maintenance

- Monitor container health regularly
- Update dependencies monthly
- Review and rotate API keys quarterly
- Backup extracted data regularly
- Test disaster recovery procedures
