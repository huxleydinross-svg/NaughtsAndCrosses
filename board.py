<<<<<<< HEAD
from typing import Literal


class Board:
    def __init__(self):
        self.board = [
            ["O", None, "X"],
            [None, "X", None],
            ["X", None, "X"]
        ]

    def __str__(self) -> str:
        return "---------\n".join((" | ".join(item if item else " " for item in row) + "\n") for row in self.board)

    def placePiece(self, piece: Literal["X", "O"], pos:tuple[int,int]):
        x,y = pos
        self.board[x][y] = piece

    def checkWin(self) -> Literal["X", "O", False]:
        for piece in ("X","O"):
            diagonal_win1 = True
            diagonal_win2 = True
            
            for i in range(3):

                #horizontal
                win = True
                for j in range(3):
                    if self.board[i][j] != piece:
                        win = False
                        break
                    
                if win == True:
                    return piece

                #verticle 
                win = True
                for j in range(3):
                    if self.board[j][i] != piece:
                        win = False
                        break
                if win == True:
                    return piece

                #diagonal
                if self.board[i][i] != piece:
                    diagonal_win1 = False
                
                if self.board[i][abs(i-2)] != piece:
                    diagonal_win2 = False
                
            if diagonal_win1 or diagonal_win2:
                return piece
                
        
        return False
        


b = Board()
print(b)
print(b.checkWin())
=======
from typing import Literal


class Board:
    def __init__(self, board: None | list[list[str|None]] = None):
        if not board:
            self.board = [
                [None, None, None],
                [None, None, None],
                [None, None, None]
            ]
        else:
            self.board = board

    def __str__(self) -> str:
        return "---------\n".join((" | ".join(item if item else " " for item in row) + "\n") for row in self.board)

    def placePiece(self, piece: Literal["X", "O"], pos:tuple[int,int]):
        x,y = pos
        self.board[x][y] = piece

    def checkWin(self) -> Literal["X", "O", False]:
        pass

b = Board()
print(b)
b.placePiece( "X", (1,1))
print(b)
>>>>>>> 758415133051233a1926c77c6349d6dac742eaa6
