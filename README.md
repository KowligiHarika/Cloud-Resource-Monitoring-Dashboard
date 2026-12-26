# Cloud Resource Monitoring Dashboard

🚀 **Live Demo:** https://cloud-resource-monitoring-dashboard.onrender.com

A Flask dashboard that displays illustrative demo metrics by default and can query Azure Monitor for a real Azure resource.

## Features
- Dashboard cards for CPU, memory and network examples.
- Demo mode works without Azure credentials.
- Optional Azure Monitor query for average CPU percentage over the last hour.
- Uses `DefaultAzureCredential` rather than storing credentials in source code.

## Run demo mode
1. Install Python 3.10+.
2. Create/activate a virtual environment.
3. Run `pip install -r requirements.txt`.
4. Run `python app.py`.
5. Open `http://127.0.0.1:5000`.

## Connect to Azure
1. Create or select an Azure resource that supports the `Percentage CPU` metric.
2. Sign in with Azure CLI using `az login` (or configure another supported DefaultAzureCredential method).
3. Give the signed-in identity permission to read monitoring data for that resource (for example, an appropriate Monitoring Reader role).
4. Copy the resource's full Azure Resource ID from the portal.
5. Enter the resource ID in the dashboard and select **Query Azure**.

## Important
Demo metrics are illustrative sample values, not real measurements. Live Azure queries require a valid resource, permissions and authentication. The hosted demo uses demo mode unless its hosting environment is separately configured with Azure credentials. Azure resources may cost money; check pricing and budgets before provisioning anything. The starter queries CPU only; extend it for other metrics supported by your resource type.
