class Room:
    
    def __init__(self, room_no, room_type, price):
        self.room_no = room_no
        self.room_type = room_type
        self.price = price

    def to_dict(self):
        return {
            "room_no": self.room_no,
            "room_type": self.room_type,
            "price": self.price
        }