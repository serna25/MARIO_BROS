import pyxel
import constants

class Background:
    """A class that draws the background and belts with the following attributes:
    width: The width of the background.
    height: The height of the background.
    belt_0_tm: tilemap for the generation belt
    belt_even_tm: tilemap for even belts
    belt_odd_tm: tilemap for odd belts
    __background_tuple: a tuple used in bltm to draw the background.
    __doors_tuple: a tuple used in blt to draw the doors.
    __belts_tuple: a tuple used in blt to draw the belt."""
    def __init__(self):
        self.width = 272
        self.height = 168
        self.door_open = "none" #needs setter
        self.belt_0_tm = 2
        self.belt_even_tm = 2
        self.belt_odd_tm = 2

        self.__background_tuple = (
            (696, 72, self.width, self.height, 0),
            (696, 328, self.width, self.height, 0),
            (696, 520, self.width, self.height, 0),
            (696, 72, self.width, self.height, 0))
        self.__doors_tuple = (
        (0, 144, 1, 16, 16, 16, 16, 0),
        (256, 120, 1, 16, 48, 16, 16, 0),
        )
        self.__belts_tuple = ((0, 0, 40, 8, 0),(0, 0, 80, 8, 0),(0, 16, 80, 8, 0))

    @property
    def width(self) -> int:
        return self.__width
    @width.setter
    def width(self, width: int):
        if not isinstance(width, int):
            raise TypeError("width must be an integer")
        else:
            self.__width = width

    @property
    def height(self):
        return self.__height
    @height.setter
    def height(self, height: int):
        if not isinstance(height, int):
            raise TypeError("width must be an integer")
        else:
            self.__height = height

    @property
    def belt_0_tm(self) -> int:
        return self.__belt_0_tm
    @belt_0_tm.setter
    def belt_0_tm(self, belt_0_tm: int):
        if not isinstance(belt_0_tm, int):
            raise TypeError("belt_0_tm must be an integer")
        else:
            self.__belt_0_tm = belt_0_tm

    @property
    def belt_even_tm(self) -> int:
        return self.__belt_even_tm
    @belt_even_tm.setter
    def belt_even_tm(self, belt_even_tm: int):
        if not isinstance(belt_even_tm, int):
            raise TypeError("belt_even_tm must be an integer")
        else:
            self.__belt_even_tm = belt_even_tm

    @property
    def belt_odd_tm(self) -> int:
        return self.__belt_odd_tm
    @belt_odd_tm.setter
    def belt_odd_tm(self, belt_odd_tm: int):
        if not isinstance(belt_odd_tm, int):
            raise TypeError("belt_odd_tm must be an integer")
        else:
            self.__belt_odd_tm = belt_odd_tm


    @property
    def door_open(self) -> str:
        return self.__door_open
    @door_open.setter
    def door_open(self, door_open: str):
        if not isinstance(door_open, str):
            raise TypeError("Door open must be an string")
        elif door_open not in ("none", "left", "right"):
            raise ValueError("Door open must be 'none', 'left', 'right'")
        else:
            self.__door_open = door_open

    def update(self, diff):
        """A function that updates the tilemap of the belts for the animation
        The image of the belts is stored from tilemaps 2 to 5. The tilemaps update
        at different tempos depending on the movement of the packages, so it's different
        according to difficulty and if it's the belt 0, even, or odd"""
        if pyxel.frame_count % constants.wait_movement[diff][0] == 0:
            self.belt_0_tm += 1
        if self.belt_0_tm == 6:
            self.belt_0_tm = 2
        if pyxel.frame_count % constants.wait_movement[diff][1] == 0:
            self.belt_even_tm += 1
        if self.belt_even_tm == 6:
            self.belt_even_tm = 2
        if pyxel.frame_count % constants.wait_movement[diff][2] == 0:
            self.belt_odd_tm += 1
        if self.belt_odd_tm == 6:
            self.belt_odd_tm = 2

    def draw(self, diff):
        """A function that draws the background and the belts. The belts are animated at the
        same speed the packages move"""
        x, y = 96, 152 #coordinates of the left-top corner of belt 1
        pyxel.bltm(x+120, y, self.belt_0_tm, *self.__belts_tuple[0]) #belt 0 animation
        pyxel.bltm(x, y, self.belt_odd_tm, *self.__belts_tuple[1]) #belt 1 animation
        for index in range(constants.max_floors[diff] // 2):
            pyxel.bltm(x, (y - 32) - (index * 32), self.belt_odd_tm, *self.__belts_tuple[1]) #odd belt animation
            pyxel.bltm(x, (y-16) - (index * 32), self.belt_even_tm, *self.__belts_tuple[2]) #even belt animation

        pyxel.bltm(0, 0, 0, *self.__background_tuple[diff]) #drawing the background
        if self.door_open == "left": #logic to open doors
            pyxel.blt(*self.__doors_tuple[0])
        elif self.door_open == "right":
            pyxel.blt(*self.__doors_tuple[1])
