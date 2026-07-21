from playing_piece import PlayingPiece

class Player:
    name : str
    playing_piece : PlayingPiece

    def __init__(self,n : str , pp : PlayingPiece):
        self.name = n
        self.playing_piece = pp

    def get_name(self):
        return self.name 
    
    def set_name(self,n:str):
        self.name = n

    def get_playing_piece(self):
        return self.playing_piece
    
    def set_playing_piece(self , pp : PlayingPiece):
        self.playing_piece = pp
