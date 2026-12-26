# Cloud Resource Monitoring Dashboard

🚀 **Live Demo:** https://cloud-resource-monitoring-dashboard.onrender.com

A Flask dashboard with illustrative demo metrics and an optional Azure Monitor query for a selected Azure resource.

## Features
- CPU, memory and network dashboard examples.
- Demo mode works without Azure credentials.
- Optional Azure Monitor query for CPU percentage.
- Uses Azure DefaultAzureCredential; do not commit credentials.

## Run locally
1. Install Python 3.10+.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Start: `python app.py`.
5. Open `http://127.0.0.1:5000`.

## Optional Azure integration
Sign in using a supported DefaultAzureCredential method, grant the identity permission to read monitoring data, and provide a valid Azure Resource ID in the app. The sample Azure query requires a resource that exposes the requested metric.

**Demo limitation:** Without Azure authentication and configuration, displayed metrics are illustrative sample values, not live infrastructure measurements. The hosted demo should be treated as a portfolio demonstration. Azure resources may incur charges; review pricing before provisioning them.
