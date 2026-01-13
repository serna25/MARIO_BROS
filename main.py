from characters import Character
import constants
from packages import Package
from boss import Boss
from background import Background
from score import Score
from truck import Truck
import pyxel
import random


class Main:
    """The main class. This class handles the logic of the relationship between
    all the classes and objects, putting everything together. Its functions are running the
    game, handling animations, etc.
    diff: the difficulty of the game, goes from 0 (easy) to 3 (crazy)
    diff_animation_background: a value used for drawing the background in the difficulty selection
    done_difficulty: a bool that tells us if the difficulty has been already selected
    pause: a bool that helps us pause the game
    start_animation_frame: an int used for counting frames in the animation, stores the frame that the animation started
    __max_packages: the maximum number of packages that can show on the screen"""
    def __init__(self, fps):
        self.diff = 0
        self.diff_animation_background = 12
        self.done_difficulty = False
        self.pause = False
        self.start_animation_frame = 0
        pyxel.init(background.width, background.height, title="Mario Bros. Game", fps=fps)
        pyxel.load("assets/global_sprites.pyxres")
        pyxel.run(self.update, self.draw)

    @property
    def pause(self) -> bool:
        return self.__pause
    @pause.setter
    def pause(self, pause: bool):
        if not isinstance(pause, bool):
            raise TypeError("pause must be a boolean")
        else:
            self.__pause = pause

    @property
    def background_tuple(self) -> tuple:
        return self.__background_tuple
    @background_tuple.setter
    def background_tuple(self, background_tuple: tuple):
        if not isinstance(background_tuple, tuple):
            raise TypeError("Background tuple must be an tuple")
        else:
            self.__background_tuple = background_tuple

    @property
    def diff(self) -> int:
        return self.__diff
    @diff.setter
    def diff(self, diff: int):
        if not isinstance(diff, int):
            raise TypeError("Diff must be an integer")
        else:
            self.__diff = diff

    @property
    def done_difficulty(self) -> bool:
        return self.__done_difficulty
    @done_difficulty.setter
    def done_difficulty(self, done_difficulty: bool):
        if not isinstance(done_difficulty, bool):
            raise TypeError("Done difficulty must be a boolean")
        else:
            self.__done_difficulty = done_difficulty

    @property
    def __max_packages(self):
        return 1+(score.points//constants.create_package_each[self.diff])

    def __diff_select(self):
        """This function handles the difficulty selection, setting the difficulty depending
        on the user input"""
        if pyxel.btn(pyxel.KEY_1):
            self.diff = 0
            self.done_difficulty = True
            print("Difficulty selected: easy (0)")
        elif pyxel.btn(pyxel.KEY_2):
            self.diff = 1
            self.done_difficulty = True
            print("Difficulty selected: medium (1)")
        elif pyxel.btn(pyxel.KEY_3):
            self.diff = 2
            self.done_difficulty = True
            print("Difficulty selected: extreme (2)")
        elif pyxel.btn(pyxel.KEY_4):
            self.diff = 3
            self.done_difficulty = True
            print("Difficulty selected: crazy (3)")
        if pyxel.frame_count % 12 == 0:
            self.diff_animation_background += 56
        if self.diff_animation_background == 180:
            self.diff_animation_background = 12
        if pyxel.frame_count % 480 == 240 or pyxel.frame_count % 480 == 360:
            boss.image = "left_up"
        elif pyxel.frame_count % 480 == 300 or pyxel.frame_count % 480 == 420:
            boss.image = "left_down"
        if pyxel.frame_count % 480 < 240:
            boss.image = "none"
        if pyxel.frame_count % 480 == 0:
            animation_package.sprite_v = random.randint(0, 9) * 8
        animation_package.animate()

    def __diff_menu_animation(self):
        """This is the animation for the menu at the start of the game when choosing difficulty"""
        if (pyxel.frame_count // 60) % 2 == 0:
            pyxel.text(15, 101, "Select difficulty:", 7)
            pyxel.text(98, 86, 'Easy (press "1")', 7)
            pyxel.text(98, 96, 'Medium (press "2")', 7)
            pyxel.text(98, 106, 'Extreme (press "3")', 7)
            pyxel.text(98, 116, 'Crazy (press "4")', 7)

        pyxel.bltm(102, 63, 6, 12, self.diff_animation_background, 68, 42, 0, scale=4)
        if 240<(pyxel.frame_count%480)<=479:
            pyxel.blt(232, 136, 1, 16, 48, 16, 16, 0, scale=4)
        animation_package.scale = 4
        boss.scale = 4
        animation_package.draw()
        boss.draw()


    def __char_movement(self):
        """Vertical movement. using btnp instead of btn so each press is just detected once
        we changed the max_floor logic to here so we can use the tuple difficulty"""
        if pyxel.btnp(pyxel.KEY_UP) and mario.floor + 1 < constants.max_floors[self.diff]:
            mario.move("up")
            pyxel.play(1,3)
        elif pyxel.btnp(pyxel.KEY_DOWN) and mario.floor != 0:
            mario.move("down")
            pyxel.play(1,3)
        if pyxel.btnp(pyxel.KEY_W) and luigi.floor < constants.max_floors[self.diff]:
            luigi.move("up")
            pyxel.play(1, 3)
        elif pyxel.btnp(pyxel.KEY_S) and luigi.floor != 0:
            luigi.move("down")
            pyxel.play(1, 3)

    def __package_creation(self):
        create = True
        for package in packages:
            if package.belt == 0:
                create = False
        if create and len(packages) < self.__max_packages:
            packages.append(Package())
            print("Package created")


    def __package_change_belt(self):
        """A method that checks if the package is out of bounds and then waits a few frames to let
        the character pick it, if it's picked it changes belts and if it's not, it falls"""
        for package in packages:
            if not package.falling:
                if package.belt == 0:
                    if package.x < constants.belt0X_bound:
                        package.fall("left")
                    if package.x - 10 < constants.belt0X_bound and mario.floor == package.belt:
                        mario.start_animation_handing = 0
                        package.belt += 1
                        score.points += 1
                        package.x = constants.beltX_bounds[1] - 10
                        pyxel.play(1, 2)
                elif package.belt%2==1:
                    if package.x < constants.beltX_bounds[0]:
                        package.fall("left")
                    if package.x - 10 < constants.beltX_bounds[0] and luigi.floor == package.belt:
                        if package.belt == constants.max_floors[self.diff]:  # cae a la izq
                            truck.packages_in_truck+=1
                            luigi.start_animation_handing = 0
                            packages.remove(package)
                            score.points += 1
                            pyxel.play(1, 2)
                            print("package to truck")
                        else:
                            luigi.start_animation_handing = 0
                            package.belt += 1
                            score.points += 1
                            pyxel.play(1, 2)
                else:
                    if package.x > constants.beltX_bounds[1]:
                        package.fall("right")
                    if package.x + 10 > constants.beltX_bounds[1] and mario.floor == package.belt:
                        mario.start_animation_handing = 0
                        package.belt += 1
                        score.points += 1
                        pyxel.play(1, 2)
    def __animate_boss(self, package: object):
        """The int 'start_frame' is only created and initialized
        with the current frame count when 'animate_boss' is first defined."""
        frames = pyxel.frame_count - self.start_animation_frame
        self.pause = True
        if frames == 0:
            pyxel.play(2, 4)
        if package.belt % 2 == 0:
            boss.image = "left"
            boss.x, boss.y = 242, 121
            background.door_open = "right"
        else:
            boss.image = "right"
            boss.x, boss.y = 12, 145
            background.door_open = "left"
        mario.image, luigi.image = "standing", "standing"
        mario.x, mario.y = 220, 121
        luigi.x, luigi.y = 35, 145
        if (frames // 60) % 2 == 0:
            boss.image += "_up"
        elif (frames // 60) % 2 == 1:
            boss.image += "_down"
            if package.belt % 2 == 0:
                mario.image = "crying"
            else:
                luigi.image = "crying"
        if frames == 300:  # end of the animation (5 secs)
            boss.image = "none"
            background.door_open = "none"
            self.start_animation_frame = 0
            self.pause = False
            packages.remove(package)
            score.lives -= 1

    def __animate_truck(self):
        """Animation for deliveries"""
        self.pause = True
        mario.image, luigi.image = "sitting1", "sitting1"
        mario.x, mario.y = 220, 121
        luigi.x, luigi.y = 35, 145
        frames = pyxel.frame_count - self.start_animation_frame
        if (frames // 60) % 2 == 0 and frames < 240:
            truck.driver = "waving"
        elif (frames // 60) % 2 == 1 and frames < 240:
            truck.driver = "driving"
        elif 240 <= frames < 360:
            truck.x -= 1
            truck.driver = "driving"
        elif (frames // 60) % 2 == 1 and 360 <= frames < 720:
            mario.image, luigi.image = "sitting2", "sitting2"
        if (frames // 60) % 2 == 1 and 660 <= frames < 720:
            boss.image = "left_down"
            boss.x, boss.y = 242, 121
            background.door_open = "right"
        if frames == 720:
            self.start_animation_frame = 0
            background.door_open = "none"
            truck.packages_in_truck = 0
            self.pause = False

    def __game_over(self):
        """animation when you lose all lives"""
        self.pause = True
        frames = pyxel.frame_count - self.start_animation_frame
        if frames == 0:
            pyxel.play(2,5)
        pyxel.cls(0)
        mario.scale, luigi.scale = 4, 4
        luigi.x, luigi.y = 188,133
        mario.x, mario.y = 60, 133
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()
        if (frames // 60)%2==0:
            mario.image, luigi.image = "standing", "standing"
        else:
            mario.image, luigi.image = "crying", "crying"


    def __animation_trigger(self):
        """This animation checks when the animations have to be triggered and calls the needed animation
        along with setting the timing."""
        self.pause = False
        for package in packages:
            if package.falling:
                if self.start_animation_frame == 0:
                    self.start_animation_frame = pyxel.frame_count
                self.__animate_boss(package)
        if truck.delivering:
            if self.start_animation_frame == 0:
                self.start_animation_frame = pyxel.frame_count
                score.points += 10
            self.__animate_truck()
        if score.lives == 0:
            if self.start_animation_frame == 0:
                self.start_animation_frame = pyxel.frame_count
            self.__game_over()

    def update(self):
        """This function runs every frame, so here we put things that need to be checked every frame
        for example, button presses, movement, or the change of belt of packages"""
        self.__animation_trigger()
        if self.done_difficulty and not self.pause:
            self.__package_creation()
            for package in packages:
                package.update(self.diff)
            self.__char_movement()
            self.__package_change_belt()
            background.update(self.diff)
            mario.x, luigi.x= 183, 73 #if an animation happens, we want them to go back to their inital x
            mario.update()
            luigi.update()
            luigi.hand_package(self.diff)
            mario.hand_package(self.diff)
            boss.update()
            truck.update(self.diff)


        elif not self.done_difficulty:
            self.__diff_select()


    def draw(self):
        """This function draws everything, calling all the draw functions when they need to be called"""
        pyxel.cls(0)
        if self.done_difficulty:
            if score.lives == 0:
                pyxel.blt(150, 70, 0, 80, 0, 32, 16, 0, scale=6) #GAME OVER letters
                pyxel.text(2,2,'Press "Q" to quit', 7)
                mario.draw()
                luigi.draw()
            else:
                for package in packages:
                    package.draw()
                background.draw(self.diff)
                mario.draw()
                luigi.draw()
                truck.draw()
                boss.draw()
                score.draw()

        elif score.lives != 0:
            self.__diff_menu_animation()

score = Score()
background = Background()
animation_package = Package(280) #a package created just for the starting animation
mario = Character(0, 16)
luigi = Character(1, 0)
boss = Boss(188,133, "none")
truck = Truck()
packages = []

fps = 60
main = Main(fps)