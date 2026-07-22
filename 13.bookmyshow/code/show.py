from datetime import date , time 
from movie import Movie
from seat_status import SeatStatus

class Show:
    movie : Movie
    show_date : date
    start_time : time
    seat_status : dict[str,SeatStatus]

    def __init__(self,movie,show_date,show_time):
        self.movie = movie
        self.show_date = show_date
        self.start_time = show_time
        self.seat_status = {}

    def confirm_seats(self,seat_ids : list[str]):
        for seat_id in seat_ids:
            self.seat_status[seat_id] = SeatStatus.BOOKED

    def release_seats(self,seat_ids : list[str]):
        for seat_id in seat_ids:
            self.seat_status[seat_id] = SeatStatus.AVAILABLE

    
