# app.py: A simple Flask API to ingest events.
from flask import Flask, request, jsonify
import logging
from prometheus_client import Counter, Histogram, make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware
import time

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
app = Flask(__name__)

# Prometheus Metrics
REQUEST_LATENCY = Histogram('http_server_requests_seconds', 'Request latency', ['method', 'endpoint'])
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'status'])
# Add a WSGI middleware to expose the /metrics endpoint.
app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {'/metrics': make_wsgi_app()})

@app.route('/ingest', methods=['POST'])
def ingest_event():
    """Receives an event, logs it, and returns a success response."""
    start_time = time.time()
    event_data = request.get_json()
    if not event_data:
        logging.warning("Received request with no JSON data.")
        REQUEST_COUNT.labels(method='POST', endpoint='/ingest', status='400').inc()
        return jsonify({"error": "Invalid input"}), 400
    
    logging.info(f"Received event: {event_data}")
    # In a real app, this would be published to a message queue.
    
    latency = time.time() - start_time
    REQUEST_LATENCY.labels(method='POST', endpoint='/ingest').observe(latency)
    REQUEST_COUNT.labels(method='POST', endpoint='/ingest', status='201').inc()
    return jsonify({"status": "success", "message": "Event received"}), 201

@app.route('/health', methods=['GET'])
def health_check():
    """A simple health check endpoint for Kubernetes probes."""
    return jsonify({"status": "ok"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)