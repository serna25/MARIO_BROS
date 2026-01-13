import constants
import pyxel
class Truck:
    """A truck class with the following attributes:
    x: the x coordinate
    y: the y coordinate
    driver: a string that tells us if the driver is hidden, waving or driving
    sprite_truck_v: the y coordinate in the asset to draw the truck
    packages_in_truck: the number of packages in the truck"""
    def __init__(self):
        self.x = 5
        self.y = 0
        self.driver = "none"
        self.sprite_truck_v= 0
        self.packages_in_truck=0

    @property
    def delivering(self):
        return self.packages_in_truck==8

    @property
    def image_coords(self):
        return constants.image_truck[self.packages_in_truck]

    @property
    def packages_in_truck(self):
        return self.__packages_in_truck
    @packages_in_truck.setter
    def packages_in_truck (self, packages_in_truck: int):
        if not isinstance( packages_in_truck, int):
            raise  TypeError ("Must be integers")
        if packages_in_truck>8:
            raise ValueError ("can be more than 8 packages in the truck")
        else:
            self.__packages_in_truck= packages_in_truck

    @property
    def x(self):
        return self.__x
    @x.setter
    def x (self, x: int):
        if not isinstance(x, int):
            raise TypeError("X has to be a integer")
        else:
            self.__x = x
            #x can be negative so the truck animation does not crash the game

    @property
    def y(self):
        return self.__y
    @y.setter
    def y (self, y):
        if not isinstance( y, int):
            raise TypeError("Y has to be a integer")
        elif y < 0:
            raise ValueError("Y has to be greater or equal to 0")
        else:
            self.__y = y

    @property
    def driver(self):
        return self.__driver
    @driver.setter
    def driver(self, driver: str):
        if not isinstance(driver, str):
            raise TypeError("Driver has to be a string")
        elif driver not in ("none", "driving", "waving"):
            raise ValueError('driver can only be "none", "driving" or "waving"')
        else:
            self.__driver = driver

    def update(self, diff):
        """Sets its height, x coordinate and hides the driver while the game is playing"""
        self.y = constants.truckY[diff]
        self.x = 5
        self.driver = "none"

    def draw(self):
        """Draws the truck on the screen"""
        pyxel.blt(self.x , self.y, 0, *self.image_coords, 47, 31, 0)
        if self.driver == "driving":
            pyxel.blt(self.x, self.y, 0, 112, 16, 16, 16, 3)
        elif self.driver == "waving":
            pyxel.blt(self.x, self.y, 0, 112, 32, 16, 16, 3)