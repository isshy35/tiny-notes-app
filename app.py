
from flask import Flask, jsonify

app = Flask(__name__)

# Notes stored temporarily in memory
notes = [
    {"id": 1, "content": "My first note"},
    {"id": 2, "content": "Learning Docker"}
]

# Route 1: Welcome message
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Tiny Notes App!"
    })

# Route 2: Display all notes
@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)

# Route 3: Application health check
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
