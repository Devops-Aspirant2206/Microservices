
from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/orders")
def orders():
    return jsonify({"orders": ["Order 1", "Order 2", "Order 3"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)