from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/signals')
def signals():
    return jsonify({
        "pair": "XAUUSD",
        "action": "BUY",
        "entry": 2350,
        "sl": 2345,
        "tp": 2360
    })

if __name__ == "__main__":
    app.run()
