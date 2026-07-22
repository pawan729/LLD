from seat_category import SeatCategory


class Seat:
    seat_id : str
    seat_category : SeatCategory

    def __init__(self, seat_id : str, seat_category : SeatCategory):
        self.seat_id = seat_id
        self.seat_category = seat_category

