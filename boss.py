import constants
import pyxel

class Boss:
    """A class that represents the boss, with the following attributes:
    x: the x coordinate
    y: the y coordinate
    image: a string containing the image of the boss
    scale: the scale for drawing (used in the animation)
    __sprite_v: the v coordinate of the image in the resource depending on the image"""

    def __init__(self, x:int, y:int, image:str):
        self.x = x
        self.y = y
        self.image = image
        self.scale = 1

    @property
    def x(self):
        return self.__x
    @x.setter
    def x (self, x: int):
        if not isinstance(x, int):
            raise TypeError("X has to be a integer")
        if x<0:
            raise ValueError ("X has to be greater than 0")
        else:
            self.__x = x

    @property
    def y(self):
        return self.__y
    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("Y has to be a integer")
        if y < 0:
            raise ValueError("Y has to be greater than 0")
        else:
            self.__y = y

    @property
    def image(self):
        return self.__image
    @image.setter
    def image(self, image: str):
        if not isinstance(image, str):
            raise TypeError("Image has to be a string")
        else:
            self.__image = image

    @property
    def __sprite_v(self):
        return constants.image_boss[self.image]

    def update(self):
        """Only runs when no animation is playing. Changes the image to none to hide the boss and
        sets the scale to 1"""
        self.image = "none"
        self.scale = 1

    def draw (self):
        """Draws the boss on the screen"""
        pyxel.blt(self.x, self.y, 0, 32, self.__sprite_v, 16, 16, 0, scale=self.scale)
