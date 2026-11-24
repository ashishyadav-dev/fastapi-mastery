from flask import Flask, jsonify, request
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Flask Docker Demo!",
        "status": "success",
        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

@app.route("/greet/<name>")
def greet(name):
    return jsonify({
        "message": f"Hello, {name}! Docker container ke andar Flask mast chal rha hai.",
        "user": name
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "uptime": "OK"
    })

if __name__ == "__main__":
    # Host must be 0.0.0.0 so that it is accessible outside the container
    app.run(host="0.0.0.0", port=5000, debug=True)
