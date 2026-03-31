from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/status')
def status():
    return jsonify({"status": "Mission Control backend running"})

if __name__ == '__main__':
    app.run(debug=True)