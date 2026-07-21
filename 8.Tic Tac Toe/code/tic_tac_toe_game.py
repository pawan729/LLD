from player import Player
from board import Board
from playing_piece_x import PlayingPieceX
from playing_piece_o import PlayingPieceO
from piece_type import PieceType
from game_status import GameStatus

class TicTacToeGame:
    players : list[Player]
    board : Board
    current : int
    winner : Player

    def __init__(self,n1 : str , n2 : str , sz : int):
        self.board = Board(sz)
        self.current = 0
        self.players = []
        self.players.append(Player(n1,PlayingPieceX()))
        self.players.append(Player(n2,PlayingPieceO()))

    def start_game(self) -> GameStatus:
        while True:
            self.board.print_board()

            empty = self.board.get_free_cells()

            if not empty:
                return GameStatus.DRAW

            print(f"{self.players[self.current].get_name()} , please select the coordinates")

            i = int(input("enter i  coordinate :"))
            j = int(input("enter i  coordinate :"))

            move = self.board.add_piece(i,j,self.players[self.current].get_playing_piece())

            if not move:
                print("enter valid move")
                continue

            isWinning = self.check_for_winner(i,j,self.players[self.current].playing_piece.piece_type)

            if isWinning:
                self.winner = self.players[self.current]
                print(f"{self.players[self.current].get_name()} wins the game")
                return GameStatus.WIN
            
            self.current += 1
            self.current %= 2
            

    def check_for_winner(self,r : int,c : int,pt : PieceType):
        row_match = True
        col_match = True
        diag_match = True
        anti_diag_match = True

        for i in range (self.board.size):
            if self.board.board[r][i] is None or self.board.board[r][i].piece_type != pt:
                row_match = False
                break

        for i in range (self.board.size):
            if self.board.board[i][c] is None or self.board.board[i][c].piece_type != pt:
                col_match = False
                break

        for i in range(self.board.size):
            if self.board.board[i][i] is None or self.board.board[i][i].piece_type != pt:
                diag_match = False
                break
        col = self.board.size-1
        for i in range(self.board.size):
            if self.board.board[i][col] is None or self.board.board[i][col].piece_type != pt:
                anti_diag_match = False
                break
            col -= 1

        return row_match or col_match or diag_match or anti_diag_match






tttg = TicTacToeGame("Ram","Shyam",3)
tttg.start_game()

