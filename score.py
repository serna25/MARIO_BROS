import pyxel
import constants

class Score:
    """A class that handles the score, counting the points, lives and deliveries,
    with the following attributes:
    points: the number of points
    lives: the number of lives
    deliveries: the number of deliveries
    resets: the number of resets, used to know when to reset the lives"""
    def __init__(self):
        self.points = 0
        self.lives = 3
        self.deliveries = 0
        self.resets = 0

    @property
    def points(self) -> int:
        return self.__points
    @points.setter
    def points(self, points: int):
        if not isinstance(points, int):
            raise TypeError("Score must be a integer")
        elif points < 0:
            raise ValueError("Score cannot be negative")
        else:
            self.__points = points

    @property
    def lives(self) -> int:
        return self.__lives
    @lives.setter
    def lives(self, lives: int):
        if not isinstance(lives, int):
            raise TypeError("Lives must be a integer")
        elif lives < 0:
            raise ValueError("Lives cannot be negative")
        else:
            self.__lives = lives

    @property
    def deliveries(self) -> int:
        return self.__deliveries
    @deliveries.setter
    def deliveries(self, deliveries: int):
        if not isinstance(deliveries, int):
            raise TypeError("Deliveries must be a integer")
        elif deliveries < 0:
            raise ValueError("Deliveries cannot be negative")
        else:
            self.__deliveries = deliveries

    def update(self, diff):
        """This handles the reset of lives when a number of deliveries has been reached"""
        n = constants.reset_lives_deliv[diff]
        if diff != 3:
            if (self.deliveries - self.resets*n) == n:
                self.lives = 3
                self.resets += 1


    def draw(self):
        """shows the lives and points in the screen"""
        pyxel.text(2, 2, f"Points: {self.points}", 7)
        for index in range(self.__lives):
            pyxel.blt(220+index*16, 2, 0, 112, 0, 16, 16, 0)
