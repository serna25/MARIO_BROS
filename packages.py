import constants
import pyxel

class Package:
    """This class represents a package object, with the following attributes:
    x: the x coordinate
    y: the y coordinate
    image: the image of the package in a string
    belt: the belt the package is
    falling: bool that tells whether the package is falling
    sprite_v: the y coordinate of the sprite in the asset
    __passed_x_center: bool that tells if the package passed the x center
    rotation: integer that tells us the rotation, used for the falling animation
    scale: integer that tells us the scale, used for the difficulty animation
    """
    def __init__(self, x:int = 250):
        self.x = x
        self.y = 0
        self.image = "level1"
        self.belt = 0
        self.falling = False #needs seter
        self.sprite_v = 0
        self.__passed_x_center = False
        self.rotation = 0
        self.scale = 1


    @property
    def belt(self):
        return self.__belt
    @belt.setter
    def belt(self, belt:int):
        if not isinstance(belt, int):
            raise TypeError("belt must be an integer")
        elif not (0 <= belt <= 9):
            raise ValueError("belt can't be negative or more than the max amount of belts")
        self.__belt = belt

    @property
    def y(self):
        return self.__y
    @y.setter
    def y (self, y:int):
        if not isinstance(y, int):
            raise TypeError ("Y has to be a integer")
        if y< 0:
            raise ValueError("Y has to be greater than 0")
        self.__y= y

    @property
    def x(self):
        return self.__x
    @x.setter
    def x(self, x: int):
        if not isinstance(x,int):
            raise TypeError("X has to be a integer")
        if x<0:
            raise ValueError ("X has to be greater than 0")
        else:
            self.__x = x

    @property
    def image(self):
        return self.__image
    @image.setter
    def image(self, image:str):
        if not isinstance(image, str):
            raise TypeError("Image has to be a string")
        self.__image= image

    def move(self, diff):
        """Moves the package depending on the belt. It moves each "wait" frames, and
        that frames are decided depending on the difficulty and belt set in the constants"""
        if self.belt == 0:
            wait = constants.wait_movement[diff][0]
        elif self.belt % 2 == 0:
            wait = constants.wait_movement[diff][1]
        else:
            wait = constants.wait_movement[diff][2]
        if pyxel.frame_count%wait == 0 and not self.falling:
            if self.belt == 0:
                self.x -= 1
            elif self.belt%2 == 0:
                self.x += 1
            else:
                self.x -= 1

    def fall(self, direction):
        """Creates the falling animation with rotation, receiving
         the direction from main.py"""
        self.falling = True
        print("Package fell")
        if direction == "right":
            self.rotation=30
            self.x+= 5
            self.y+=3
        elif direction == "left":
            self.rotation=-30
            self.x-=5
            self.y+=3

    def animate(self):
        """A function used for the animation in the difficulty selection"""
        self.x -=1
        if self.x > 75:
            self.y = 32
            self.rotation = 0
        else:
            if self.rotation > -66:
                self.rotation -= 6
            elif self.rotation != -90:
                self.rotation -= 2
            if self.x < 60:
                self.y += 3
            elif self.x < 40:
                self.y += 2
            else:
                self.y += 1
        if self.y > 168:
            print(self.x)
            self.x = 499
            self.y = 32

    def update(self, diff):
        """Triggers the move function and changes the image when it passes the center"""
        self.move(diff)
        center_x = 128
        if not self.falling:
            if self.x==center_x and not self.__passed_x_center:
                self.sprite_v+=8
                self.__passed_x_center= True
                if self.belt == constants.max_floors[diff]:
                    self.sprite_v= 72
                if diff==1 and self.belt==constants.max_floors[1]-1:
                    self.sprite_v= 64
                if diff == 1 and self.belt == constants.max_floors[1] - 2:
                    self.sprite_v = 56
        if not self.falling:
            if self.__passed_x_center == True:
                if self.x!=center_x:
                    self.__passed_x_center= False
        for index in range(len(constants.beltY)):
            if index == self.belt:
                self.y = constants.beltY[index]

    def draw(self):
        """Draws the packages"""
        pyxel.blt(self.x, self.y, 0, 64, self.sprite_v, 16, 8, 0, scale= self.scale, rotate= self.rotation)