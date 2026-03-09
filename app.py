from flask import Flask, jsonify
from database import init_db
from routes import tasks_bp

app = Flask(__name__)
app.register_blueprint(tasks_bp)

@app.route("/", methods=["GET"])
def index():
    return jsonify({"message": "Task Manager API is running"}), 200

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Endpoint not found."}), 404

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
    