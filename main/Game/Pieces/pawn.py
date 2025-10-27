import Piece

class Pawn(Piece):
    def __init__(self, color, position):
        super().__init__(color)
        self.has_moved = False
        self.set_position(position)
