class Piece:
    """Base class for all game pieces."""
    def __init__(self, color):
        self.color = color
        self.position = (0, 0)

    def set_position(self, position):
        self.position = position

    def get_color(self):
        return self.color

    def get_position(self):
        return self.position
