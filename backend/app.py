from flask import Flask, jsonify
from flask_cors import CORS

from routes.room_routes import room_bp
from routes.booking_routes import booking_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(room_bp)
app.register_blueprint(booking_bp)


@app.route('/')
def api_info():
    """Root route — shows available API endpoints."""
    return jsonify({
        "service": "Hotel Booking System — Backend API",
        "version": "1.0",
        "status": "running",
        "endpoints": {
            "GET  /api/rooms":            "List all rooms",
            "POST /api/rooms":            "Add a room  {room_no, room_type, price}",
            "GET  /api/bookings":         "List all bookings",
            "POST /api/book/<room_no>":   "Book a room {customer_name}"
        }
    }), 200


@app.route('/api/health')
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
