from flask import Blueprint, request, jsonify
from services.booking_service import add_booking, get_bookings

booking_bp = Blueprint('booking_bp', __name__)


@booking_bp.route('/api/bookings', methods=['GET'])
def list_bookings():
    """Return all bookings as JSON."""
    bookings = get_bookings()
    for b in bookings:
        b['_id'] = str(b['_id'])
    return jsonify(bookings), 200


@booking_bp.route('/api/book/<room_no>', methods=['POST'])
def book_room(room_no):
    """Book a room. Expects JSON body with customer_name."""
    data = request.get_json()
    if not data or not data.get('customer_name'):
        return jsonify({"error": "customer_name is required"}), 400

    booking_data = {
        "customer_name": data['customer_name'],
        "room_no": room_no
    }

    add_booking(booking_data)

    # PyMongo mutates booking_data and inserts _id — return a clean dict without it
    return jsonify({
        "message": "Room booked successfully",
        "booking": {
            "customer_name": data['customer_name'],
            "room_no": room_no
        }
    }), 201
