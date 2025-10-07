# app.py: A Flask app that exposes custom business metrics for Prometheus.
from flask import Flask
from prometheus_client import Counter, Gauge, generate_latest, REGISTRY
import random

app = Flask(__name__)

# Define custom Prometheus metrics.
TOTAL_EVENTS_PROCESSED = Counter('orion_events_processed_total', 'Total number of events processed by Orion.')
CURRENT_ACTIVE_USERS = Gauge('orion_active_users_current', 'Current number of active users on the platform.')

@app.route('/metrics')
def metrics():
    """Generates and returns metrics for Prometheus to scrape."""
    # Simulate business activity.
    TOTAL_EVENTS_PROCESSED.inc(random.randint(1, 10))
    CURRENT_ACTIVE_USERS.set(random.randint(100, 500))
    return generate_latest(REGISTRY)

@app.route('/health')
def health_check():
    """A simple health check endpoint."""
    return 'OK'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)