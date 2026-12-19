
from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/order")
def order():
    return jsonify({"order": "Order 1"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)