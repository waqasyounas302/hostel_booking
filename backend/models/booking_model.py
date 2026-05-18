class Booking:
    
    def __init__(self, customer_name, room_no):
        self.customer_name = customer_name
        self.room_no = room_no

    def to_dict(self):
        return {
            "customer_name": self.customer_name,
            "room_no": self.room_no
        }