from flask import Flask, jsonify


app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({
        "name": "NeuroBridge",
        "description": "Neural network integration framework for Unreal Engine 5"
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
