# application/app.py
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Retail E-Commerce",
        "status": "Running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/products")
def products():
    return jsonify([
        {"id": 1, "name": "Laptop"},
        {"id": 2, "name": "Mobile"},
        {"id": 3, "name": "Headphones"}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
