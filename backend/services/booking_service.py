from database.mongodb import bookings_collection

def add_booking(data):

    bookings_collection.insert_one(data)

def get_bookings():

    return list(bookings_collection.find())