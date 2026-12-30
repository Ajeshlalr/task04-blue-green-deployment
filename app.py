from flask import Flask, jsonify
import os

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "1.0")
COLOR = os.getenv("APP_COLOR", "BLUE")

@app.route("/")
def home():
    return jsonify({
        "application": "Task 04 Blue-Green Deployment",
        "version": VERSION,
        "environment": COLOR,
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "version": VERSION,
        "environment": COLOR
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
