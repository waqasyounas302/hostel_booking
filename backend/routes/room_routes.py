from flask import Blueprint, request, jsonify
from services.room_service import get_rooms, add_room

room_bp = Blueprint('room_bp', __name__)


@room_bp.route('/api/rooms', methods=['GET'])
def list_rooms():
    """Return all rooms as JSON."""
    rooms = get_rooms()
    for room in rooms:
        room['_id'] = str(room['_id'])
    return jsonify(rooms), 200


@room_bp.route('/api/rooms', methods=['POST'])
def create_room():
    """Add a new room. Expects JSON body."""
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400

    room_no   = data.get('room_no')
    room_type = data.get('room_type')
    price     = data.get('price')

    if not room_no or not room_type or not price:
        return jsonify({"error": "room_no, room_type and price are required"}), 400

    add_room({"room_no": room_no, "room_type": room_type, "price": price})

    # Return a clean dict — never pass the mutated dict from add_room to jsonify
    return jsonify({
        "message": "Room added successfully",
        "room": {"room_no": room_no, "room_type": room_type, "price": price}
    }), 201
