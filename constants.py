import random
#This file contains all the constants needed for the game to run, for better organization

floorY = (147,139,123,107,91,75,59,43,27,11) #the y coordinate of the floors
beltY = (145, 145, 129, 113, 97, 81, 65, 49, 33, 17) #the y coordinate of the belts

image_boss = { "right_up": 48, "right_down": 64, "left_up": 80,
                 "left_down": 96, "none": 32} #a dictrionary for the boss to calculate its sprite_v

image_truck = {
    0: (128,0), 1: (176,0), 2: (176,32), 3: (176,64), 4: (176,96),
    5: (176, 128), 6:(176, 160), 7:(176, 192), 8:(176, 224)} #a dictionary for the truck to calculate its image
#according to the number of packages it has

char_imagesY = {
    "standing": 80, "taking_package": 48, "handing_package": 16,
    "taking_first_package": 32, "handing_last_package": 32, # these are the same value but different name for easier reading later
    "crying": 96, "sitting1": 112, "sitting2": 128} #a dictionary for the char to calculate its image cords

char_valid_images = ("standing", "taking_package", "handing_package", "taking_first_package",
                          "handing_last_package", "crying", "sitting1", "sitting2") #to check if the characters image is valid

max_floors = (5,7,9,5) #the maximum amount of floors, according to the difficulty

image_packages= {"level1": 0, "level2": 8, "level3": 16, "level4": 24,
                 "level5": 32, "level6": 40, "level7": 48, "level8": 56, "level9": 64, "level10": 72
                 } #a dictionary for the package to calculate its sprite_v according to its image_str

beltX_bounds = (91, 165) #left and right bound of the belt (middle=128)
belt0X_bound = 212 #the bound of the generator belt
truckY = (99,67,35,99) #the height of the truck according to the difficulty
create_package_each = (50, 30, 30, 10) #the game will create another package each x points (if there is not another package at belt0)
wait_movement = ((6,6,6),
                (6,6,4),
                (6,4,3),
                (6,(random.randint(3,6)),(random.randint(3,6)))) #the frames a package waits to move a pixel,
                                                                        #that changes according to the belt and difficulty

reset_lives_deliv = (3,5,5) #the lives will be reset each n deliveries, depending on the difficulty