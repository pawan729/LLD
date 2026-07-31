from seat import Seat
from datetime import date , time , timedelta
from show import Show
class Screen:
    sreen_id : int
    seats : list[Seat]
    seat_status_map : dict[date,list[Show]]

    def __init__(self,screen_id,seats):
        self.screen_id = screen_id
        self.seats = seats
        self.seat_status_map = {}

    def add_show(self,show : Show) -> bool:
        if show.show_date not in self.seat_status_map:
            self.seat_status_map[show.show_date] = []

        current_show_start_time = show.start_time
        current_show_end_time = current_show_start_time + timedelta(hours=show.movie.duration)

        for sw in self.seat_status_map[show.show_date]:
            movie = sw.movie
            duration = movie.duration
            start_time = sw.start_time
            end_time = start_time + timedelta(hours=duration)

            if(not(current_show_end_time <= start_time and current_show_start_time >= end_time)):
                print("Show time conflict with existing show")
                return False

        self.seat_status_map[show.show_date].append(show)
        return True

    def remove_show(self,show : Show):
        if show.show_date in self.seat_status_map:
            if show in self.seat_status_map[show.show_date]:
                self.seat_status_map[show.show_date].remove(show)


