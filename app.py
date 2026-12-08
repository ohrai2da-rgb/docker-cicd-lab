import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")


@app.get("/")
def index():
    return f"""
    <!DOCTYPE html>
    <html lang="ko">
    <head>
        <meta charset="UTF-8">
        <title>Docker CI/CD Lab</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f1f5f9;
                text-align: center;
                padding: 50px;
            }}
            .container {{
                background: white;
                padding: 40px;
                border-radius: 12px;
                max-width: 700px;
                margin: auto;
            }}
            h1 {{ color: #2563eb; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Docker + GitHub Actions</h1>
            <h2>RHEL CI/CD Laboratory</h2>
            <p>Application Version: {APP_VERSION}</p>
            <p>Container: {socket.gethostname()}</p>
            <a href="/health">Health Check</a>
            |
            <a href="/api/info">System Information</a>
        </div>
    </body>
    </html>
    """


@app.get("/health")
def health():
    return jsonify({"status": "healthy"})


@app.get("/api/info")
def info():
    return jsonify(
        {
            "application": "docker-cicd-lab",
            "version": APP_VERSION,
            "hostname": socket.gethostname(),
        }
    )


@app.get("/api/add/<int:a>/<int:b>")
def add(a, b):
    return jsonify({"a": a, "b": b, "result": a + b})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
