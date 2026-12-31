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
