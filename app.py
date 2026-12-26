import os
from datetime import timedelta
from flask import Flask, render_template_string, request
app = Flask(__name__)

def demo_metrics():
    return [
        {"name": "CPU Percentage", "value": 34.2, "unit": "%"},
        {"name": "Available Memory", "value": 62.8, "unit": "%"},
        {"name": "Network In", "value": 1.42, "unit": "MB"},
        {"name": "Network Out", "value": 0.87, "unit": "MB"},
    ]

def azure_metrics(resource_id):
    from azure.identity import DefaultAzureCredential
    from azure.monitor.query import MetricsQueryClient, MetricAggregationType
    client = MetricsQueryClient(DefaultAzureCredential())
    result = client.query_resource(
        resource_id,
        metric_names=["Percentage CPU"],
        timespan=timedelta(hours=1),
        granularity=timedelta(minutes=5),
        aggregations=[MetricAggregationType.AVERAGE],
    )
    values = []
    for metric in result.metrics:
        points = []
        for series in metric.timeseries:
            points.extend([p.average for p in series.data if p.average is not None])
        values.append({"name": metric.name, "value": round(sum(points)/len(points), 2) if points else "No data", "unit": "%"})
    return values

@app.route("/", methods=["GET", "POST"])
def index():
    resource_id = request.form.get("resource_id", os.getenv("AZURE_RESOURCE_ID", "")).strip()
    mode = "Demo sample metrics"
    error = None
    metrics = demo_metrics()
    if request.method == "POST":
        if not resource_id:
            error = "Enter an Azure resource ID to query live metrics."
        else:
            try:
                metrics = azure_metrics(resource_id)
                mode = "Azure Monitor (live query)"
            except Exception as exc:
                error = f"Azure query failed: {exc}"
    return render_template_string(PAGE, metrics=metrics, mode=mode, error=error, resource_id=resource_id)

PAGE = """
<!doctype html><html><head><title>Cloud Resource Monitor</title>
<style>body{font:16px Arial;max-width:900px;margin:40px auto;padding:0 18px;background:#f5f7fb;color:#202938}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px}
.card{background:white;padding:20px;border-radius:12px;box-shadow:0 2px 10px #0001}
.value{font-size:30px;font-weight:bold;color:#2056a5}.muted{color:#637083;font-size:13px}
input{width:75%;padding:10px}button{padding:10px 14px;background:#2056a5;color:white;border:0;border-radius:6px}
</style></head><body><h1>Cloud Resource Monitoring Dashboard</h1>
<p class="muted">Current view: {{mode}}</p>
<form method="post" class="card"><label>Azure resource ID (optional for demo mode)</label><br>
<input name="resource_id" value="{{resource_id}}" placeholder="/subscriptions/.../resourceGroups/.../providers/...">
<button>Query Azure</button></form>
{% if error %}<p style="color:#a22">{{error}}</p>{% endif %}
<div class="grid">{% for m in metrics %}<div class="card"><div>{{m.name}}</div>
<p class="value">{{m.value}} <small>{{m.unit}}</small></p></div>{% endfor %}</div>
<p class="muted">Demo values are illustrative, not measurements from a real Azure subscription.</p>
</body></html>
"""
if __name__ == "__main__":
    app.run(debug=True)
