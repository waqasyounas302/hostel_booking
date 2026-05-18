from database.mongodb import rooms_collection

def get_rooms():
    return list(rooms_collection.find())

def add_room(data):
    rooms_collection.insert_one(data)