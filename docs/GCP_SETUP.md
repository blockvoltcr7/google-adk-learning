# Google Cloud Platform Setup for ADK

This guide walks you through setting up GCP for Google ADK development and deployment.

## Prerequisites

- Google Cloud account with billing enabled
- gcloud CLI installed
- Basic understanding of GCP (you have Solutions Associate cert, so you're good!)

## 1. Initial GCP Setup

### Install gcloud CLI (if not already installed)

**Mac:**
```bash
brew install google-cloud-sdk
```

**Linux:**
```bash
curl https://sdk.cloud.google.com | bash
exec -l $SHELL
```

**Windows:**
Download from: https://cloud.google.com/sdk/docs/install

### Initialize gcloud

```bash
gcloud init
```

Follow the prompts to:
- Log in to your Google account
- Select or create a project
- Set default region/zone

## 2. Authentication Setup

### Application Default Credentials (ADC)

This is the primary way ADK authenticates with GCP:

```bash
gcloud auth application-default login
```

This creates credentials that your local ADK applications will use automatically.

### Service Account (for production)

```bash
# Create service account
gcloud iam service-accounts create adk-service-account \
    --display-name="ADK Service Account"

# Grant necessary roles
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
    --member="serviceAccount:adk-service-account@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/aiplatform.user"

# Create and download key
gcloud iam service-accounts keys create ~/adk-key.json \
    --iam-account=adk-service-account@YOUR_PROJECT_ID.iam.gserviceaccount.com

# Set environment variable
export GOOGLE_APPLICATION_CREDENTIALS=~/adk-key.json
```

## 3. Enable Required APIs

```bash
# Set your project
export PROJECT_ID="your-project-id"
gcloud config set project $PROJECT_ID

# Enable Vertex AI API
gcloud services enable aiplatform.googleapis.com

# Enable Cloud Storage (for deployment)
gcloud services enable storage.googleapis.com

# Enable Cloud Run (for deployment)
gcloud services enable run.googleapis.com

# Enable Container Registry (for Docker images)
gcloud services enable containerregistry.googleapis.com

# Enable Secret Manager (for API keys)
gcloud services enable secretmanager.googleapis.com
```

## 4. Create Cloud Storage Bucket

Required for Vertex AI deployment:

```bash
# Create bucket (must be globally unique)
export BUCKET_NAME="${PROJECT_ID}-adk-bucket"
gcloud storage buckets create gs://${BUCKET_NAME} \
    --location=us-central1

# Verify
gcloud storage buckets list
```

## 5. Configure Environment Variables

Create or update your `.env` file:

```bash
# In your google-adk-learning folder
cat > .env << 'EOF'
# GCP Configuration
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_CLOUD_BUCKET=your-project-id-adk-bucket

# Optional: Default model
DEFAULT_MODEL=gemini-2.0-flash

# Optional: For production
# GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account-key.json
EOF
```

## 6. Verify Setup

Test your setup with a simple Python script:

```python
# test_gcp_setup.py
import os
from google.cloud import aiplatform

# Initialize Vertex AI
project = os.getenv("GOOGLE_CLOUD_PROJECT")
location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")

aiplatform.init(project=project, location=location)

print(f"✅ Successfully connected to project: {project}")
print(f"✅ Location: {location}")
print("✅ GCP setup complete!")
```

Run it:
```bash
python test_gcp_setup.py
```

## 7. Set Up Vertex AI Agent Engine

### Create Agent Engine Instance (Optional for now)

```bash
# This is for production deployment
# You'll do this in Phase 3 (Advanced)

gcloud ai agents create my-agent-engine \
    --region=us-central1 \
    --display-name="My Agent Engine"
```

## 8. Set Up Vertex AI Memory Bank (Optional)

For persistent memory across sessions:

```bash
# Create Memory Bank
gcloud ai memory-banks create my-memory-bank \
    --region=us-central1 \
    --display-name="My Agent Memory"
```

## 9. Cost Management

### Set up budget alerts

```bash
# Create budget (replace with your amount)
gcloud billing budgets create \
    --billing-account=YOUR_BILLING_ACCOUNT_ID \
    --display-name="ADK Learning Budget" \
    --budget-amount=50 \
    --threshold-rule=percent=50 \
    --threshold-rule=percent=90 \
    --threshold-rule=percent=100
```

### Monitor usage

```bash
# Check current usage
gcloud billing accounts describe YOUR_BILLING_ACCOUNT_ID

# View Vertex AI costs
gcloud ai operations list --region=us-central1
```

### Cost-saving tips
- Use `gemini-2.0-flash` for development (cheaper than other models)
- Delete unused resources
- Use InMemorySessionService for local development
- Only deploy to Vertex AI when testing production features

## 10. Quotas and Limits

### Check quotas

```bash
# View Vertex AI quotas
gcloud compute project-info describe --project=$PROJECT_ID \
    | grep aiplatform
```

### Request quota increase (if needed)

Visit: https://console.cloud.google.com/iam-admin/quotas

Filter for:
- Service: Vertex AI API
- Metric: API requests or Model requests

## 11. Common GCP Commands for ADK

```bash
# List all enabled services
gcloud services list --enabled

# View recent Vertex AI activity
gcloud ai operations list --region=us-central1

# List deployments
gcloud ai endpoints list --region=us-central1

# View logs
gcloud logging read "resource.type=aiplatform.googleapis.com" \
    --limit=50 \
    --format=json

# Delete resources
gcloud ai endpoints delete ENDPOINT_ID --region=us-central1
```

## 12. Troubleshooting

### Issue: "Permission denied" errors
**Solution:**
```bash
# Ensure you're authenticated
gcloud auth list

# Re-authenticate if needed
gcloud auth application-default login

# Verify project
gcloud config get-value project
```

### Issue: "API not enabled"
**Solution:**
```bash
# Enable the specific API
gcloud services enable SERVICE_NAME.googleapis.com

# Example:
gcloud services enable aiplatform.googleapis.com
```

### Issue: "Quota exceeded"
**Solution:**
- Check quotas: https://console.cloud.google.com/iam-admin/quotas
- Request increase or wait for quota reset
- Use different model (e.g., gemini-2.0-flash has higher quotas)

### Issue: "Storage bucket not found"
**Solution:**
```bash
# Verify bucket exists
gcloud storage buckets list

# Create if missing
gcloud storage buckets create gs://your-bucket-name --location=us-central1
```

## 13. Security Best Practices

### 1. Never commit credentials
```bash
# Add to .gitignore
echo ".env" >> .gitignore
echo "*.json" >> .gitignore  # For service account keys
echo ".venv/" >> .gitignore
```

### 2. Use Secret Manager for API keys
```bash
# Store API key
echo -n "your-api-key" | \
    gcloud secrets create my-api-key \
    --data-file=-

# Access in code
from google.cloud import secretmanager
client = secretmanager.SecretManagerServiceClient()
name = f"projects/{project_id}/secrets/my-api-key/versions/latest"
response = client.access_secret_version(request={"name": name})
api_key = response.payload.data.decode("UTF-8")
```

### 3. Principle of least privilege
Only grant necessary IAM roles:
- Development: `roles/aiplatform.user`
- Production: Create custom role with minimal permissions

### 4. Enable audit logging
```bash
gcloud logging read "protoPayload.serviceName=aiplatform.googleapis.com" \
    --limit=10
```

## 14. Multi-Environment Setup

### Development
```bash
export GOOGLE_CLOUD_PROJECT=my-dev-project
export GOOGLE_CLOUD_LOCATION=us-central1
```

### Staging
```bash
export GOOGLE_CLOUD_PROJECT=my-staging-project
export GOOGLE_CLOUD_LOCATION=us-central1
```

### Production
```bash
export GOOGLE_CLOUD_PROJECT=my-prod-project
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/prod-key.json
```

## 15. Quick Setup Script

Save this as `setup_gcp.sh`:

```bash
#!/bin/bash

# Quick GCP setup for ADK
set -e

PROJECT_ID=$1

if [ -z "$PROJECT_ID" ]; then
    echo "Usage: ./setup_gcp.sh YOUR_PROJECT_ID"
    exit 1
fi

echo "Setting up GCP for ADK..."

# Set project
gcloud config set project $PROJECT_ID

# Enable APIs
echo "Enabling APIs..."
gcloud services enable aiplatform.googleapis.com
gcloud services enable storage.googleapis.com

# Create bucket
BUCKET_NAME="${PROJECT_ID}-adk-bucket"
echo "Creating storage bucket: ${BUCKET_NAME}"
gcloud storage buckets create gs://${BUCKET_NAME} --location=us-central1 || true

# Authenticate
echo "Setting up authentication..."
gcloud auth application-default login

# Create .env
cat > .env << EOF
GOOGLE_CLOUD_PROJECT=${PROJECT_ID}
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_CLOUD_BUCKET=${BUCKET_NAME}
DEFAULT_MODEL=gemini-2.0-flash
EOF

echo "✅ GCP setup complete!"
echo "✅ Project: ${PROJECT_ID}"
echo "✅ Bucket: ${BUCKET_NAME}"
echo "✅ .env file created"
```

Make it executable:
```bash
chmod +x setup_gcp.sh
./setup_gcp.sh your-project-id
```

---

## Summary Checklist

- [ ] gcloud CLI installed
- [ ] Authenticated with `gcloud auth application-default login`
- [ ] Project created and set
- [ ] Vertex AI API enabled
- [ ] Cloud Storage bucket created
- [ ] Environment variables configured (.env file)
- [ ] Setup verified with test script
- [ ] Budget alerts configured
- [ ] .gitignore updated to exclude credentials

---

**Next**: Check `BEST_PRACTICES.md` for development guidelines
