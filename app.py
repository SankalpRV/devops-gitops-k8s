import os
import socket
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# ------------------------------------------------------------------
# CONFIGURATION VARIABLES
# These can be customized dynamically using Kubernetes ConfigMaps
# ------------------------------------------------------------------
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "Development")
POD_NAME = socket.gethostname()


@app.route("/")
def home():
    # Renders the visual dashboard template and injects dynamic server variables
    return render_template(
        "index.html",
        version=APP_VERSION,
        environment=ENVIRONMENT,
        pod_name=POD_NAME
    )


@app.route("/health")
def health():
    # Standard health check endpoint for Kubernetes Liveness & Readiness Probes
    return jsonify({
        "status": "UP",
        "pod": POD_NAME,
        "version": APP_VERSION,
        "environment": ENVIRONMENT
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
