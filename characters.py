import constants
import pyxel

class Character:
    """This class would define characters Mario and Luigi. It needs the following attributes:
    x: its horizontal position
    y: its vertical position
    direction: its direction (up or down) for movement between floors, updated in main.py
    image: its image so it changes depending on if it's mario or luigi, movement, or situation
    __image_x: the x coordinate of the image in the asset, 16 for mario and 0 for luigi
    __image_cords: the coordinates of the image in the asset, calculated with __image_x and
        the y given by the constants
    __draw_tuple: a tuple used to draw, containing size (16x16) and colkey 0 (black)
    """
    def __init__(self, floor: int, img_x:int):
        self.x = 0
        self.floor = floor
        if not isinstance(img_x, int):
            raise TypeError("img_x must be a integer")
        self.__image_x = img_x #will be 16 for mario and 0 for luigi
        self.y = 0
        self.direction = ""
        self.image = "taking_package"
        self.__drawTuple = (16, 16, 0)
        self.handing = False #needs setter
        self.start_animation_handing = 1
        self.scale = 1


    #the following are the setters
    @property
    def x(self) -> int:
        return self.__x
    @x.setter
    def x(self, x):
        if not isinstance(x, int):
            raise TypeError("x must be an integer")
        elif x < 0:
            raise ValueError("x must be positive")
        else:
            self.__x = x

    @property
    def y(self) -> int:
        return self.__y
    @y.setter
    def y(self, y):
        if not isinstance(y, int):
            raise TypeError("y must be an integer")
        elif y < 0:
            raise ValueError("y must be positive")
        else:
            self.__y = y

    @property
    def floor(self) -> int:
        """This attribute will be used to know which floor the character is. Then, in the update function at
        main.py, the character will set its y according to the floor he is"""
        return self.__floor
    @floor.setter
    def floor(self, floor: int):
        if not isinstance(floor, int):
            raise TypeError("level must be an integer")
        elif floor < 0:
            raise ValueError("level can't be negative")
        else:
            self.__floor = floor

    @property
    def direction(self) -> str:
        return self.__direction
    @direction.setter
    def direction(self, direction: str):
        if not isinstance(direction, str):
            raise TypeError("direction must be a string")
        else:
            self.__direction = direction

    @property
    def image(self) -> str:
        return self.__image
    @image.setter
    def image(self, image: str):
        """we want image to be a string"""
        if not isinstance(image, str):
            raise TypeError("image must be a string")
        elif image not in constants.char_valid_images:
            raise ValueError("image isn't a valid image")
        self.__image = image

    @property
    def handing(self) -> bool:
        return self.__handing
    @handing.setter
    def handing(self, handing: bool):
        if not isinstance(handing, bool):
            raise TypeError("handing must be a boolean")
        else:
            self.__handing = handing

    @property
    def start_animation_handing(self) -> int:
        return self.__start_animation_handing
    @start_animation_handing.setter
    def start_animation_handing(self, start_animation_handing: int):
        if not isinstance(start_animation_handing, int):
            raise TypeError("start_animation_handing must be a integer")
        elif start_animation_handing < 0:
            raise ValueError("start_animation_handing can't be negative")
        else:
            self.__start_animation_handing = start_animation_handing

    @property
    def scale(self) -> int:
        return self.__scale
    @scale.setter
    def scale(self, scale: int):
        if not isinstance(scale, int):
            raise TypeError("scale must be a integer")
        elif scale < 0:
            raise ValueError("scale can't be negative")
        else:
            self.__scale = scale

    @property
    def __image_cords(self) -> tuple:
        return (self.__image_x, constants.char_imagesY[self.image])

    def hand_package(self, diff):
        """handles the animation of the character lifting his hands when handing a package.
        It lasts 40 frames (0.67s), but can be interrupted by changing floors or an event
        like a package falling"""
        if self.start_animation_handing == 0:
            print("handing package")
            self.start_animation_handing = pyxel.frame_count
            self.handing = True
        time = pyxel.frame_count - self.start_animation_handing
        if time < 40 and self.handing:
            if self.floor == constants.max_floors[diff]:
                self.image = "handing_last_package"
            else:
                self.image = "handing_package"
        elif time > 40:
            self.handing = False


    def __update_image(self):
        """This method updates the image according to the floor the character is."""
        if self.floor == 0:
            self.image = "taking_first_package"
        else:
            self.image = "taking_package"

    def move(self, direction: str):
        """This function will be used to move the character, using the direction given
        in the update function in main.py"""
        if direction == "up":
            self.floor += 2
            self.handing = False
        elif direction == "down" and self.floor != 0 and self.floor != 1:
            self.floor -= 2 #+-2 so it doesn't change from even to odd and vice versa
            self.handing = False

    def update(self):
        """This function updates the y coordinate and the image according to the floor"""
        for index in range(len(constants.floorY)):
            if index == self.floor:
                self.y = constants.floorY[index]
        if not self.handing:
            self.__update_image()

    def draw(self):
        """Drawing the character on the screen"""
        pyxel.blt(self.x, self.y, 0, *self.__image_cords, *self.__drawTuple, scale= self.scale)  # drawing mario


