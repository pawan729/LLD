from typing import Optional
from playing_piece import PlayingPiece

class Board:
    size : int
    board: list[list[Optional[PlayingPiece]]]

    def __init__(self,sz : int):
        self.size = sz
        self.board = [[None for _ in range(self.size)] for _ in range(self.size)]
    def add_piece(self,r : int,c : int,pp : PlayingPiece) -> bool:
        if self.board[r][c] is not None:
            return False
        
        self.board[r][c] = pp
        return True
    
    def get_free_cells(self):
        res : list[list[int]] = []
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] is None:
                    res.append([i,j])
        return res
    
    def print_board(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] is None:
                    print("-",end = " ")
                else :
                    print(self.board[i][j].piece_type.name,end = " ")
            print("")
