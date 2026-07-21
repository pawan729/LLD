from piece_type import PieceType

class PlayingPiece:
    piece_type : PieceType
    
    def __init__(self,pt : PieceType):
        self.piece_type = pt

