# Importing the pyxel library
import pyxel
# Importing the Chef class to be able to use it in the Board class
from chef import Chef
from ingredients import Ingredient
from square import Square

import json


class Board:
    """This class contains a simple board"""
    
    # Adding a list which represents the layout of the board.
        # You are not adding it any more
    # LAYOUT = [
    #     ['onion_box', 'egg_box', 'chorizo_box', 'worktop', 'cutting_board', 
    #         'worktop', 'blender', 'worktop','worktop','worktop','worktop', 'server'],
    #     ['floor'] * 12,
    #     ['floor'] * 12,
    #     ['floor'] * 12,
    #     ['wall','hand_over_wt', 'wall','hand_over_wt','wall','bin','wall','hand_over_wt',
    #         'wall','sink','hand_over_wt', 'wall'],
    #     ['floor'] * 12,
    #     ['floor'] * 12,
    #     ['floor'] * 12,
    #     ['tomato_box','potato_box', 'worktop','worktop','worktop','cutting_board',
    #         'worktop','pan','return_platform','plates','worktop','worktop']
    #             ]

    def __init__(self, width: int, height: int, file_name:str ):
        """ Method that creates the board.
        :param width: The width of the board
        :param height: The height of the board
        """

        with open (file_name, "r") as file:
            self.data = json.load(file)

        # Setting the attributes
        self.width = width
        self.height = height

        self.__squares = [Square(*i, self.data["squares"]) for i in self.data["layout"]]

        # self.__service_board = Square('service_board',self.data.get("squares"))

        # Building a Square object for every name in the layout.
        # Creating an empty list to store them.
        # self.__squares = []
        # # Creating a loop to do it:
        # for line in self.LAYOUT:
        #     row = []
        #     for element in line:
        #         row.append(Square(element,self.data.get("squares")))
        #     self.__squares.append(row)


        # The board will contain a Chef in the middle of it, so one of
        # the attributes of the board will be a Chef object. Note that what is
        # at the middle of the board is the top left corner of the chef.
        self.chef_lower = Chef(self.width // 2, self.height // 3 * 2 ,"lower",self.data.get("chef"))
        self.chef_upper = Chef(self.width // 2, self.height // 3 ,"upper",self.data.get("chef"))
        # In this init we also need to initialize pyxel
        # This instruction is used to initialize pyxel, see API for more
        # parameters
        pyxel.init(self.width, self.height, title="Pyxel game demo",
                   display_scale=4)
        # Loading the pyxres file with the images
        pyxel.load("sprites.pyxres")
        # Running the game, this will call the update and draw methods in every
        # frame, see API for more
        pyxel.run(self.update, self.draw)

    # Properties and setters
    @property
    def width(self) -> int:
        return self.__width

    @property
    def height(self) -> int:
        return self.__height

    @width.setter
    def width(self, width: int):
        if not isinstance(width, int):
            raise TypeError("The width must be an integer")
        elif width < 1:
            raise ValueError("The width must be a positive integer")
        else:
            self.__width = width

    @height.setter
    def height(self, height: int):
        if not isinstance(height, int):
            raise TypeError("The height must be an integer")
        elif height < 1:
            raise ValueError("The height must be a positive integer")
        else:
            self.__height = height

    def __blocked(self, chef, direction: str) -> bool:
        """True if moving the chef one pixel in that direction would overlap any square"""
        dx, dy = {"left": (-1, 0), "right": (1, 0),
                "up": (0, -1), "down": (0, 1)}[direction]
        nx, ny = chef.x + dx, chef.y + dy
        w, h = chef.image[3], chef.image[4]
        return any(sq.overlaps(nx, ny, w, h) for sq in self.__squares)

    def __move_chef(self, chef, direction: str):
        if not self.__blocked(chef, direction):
            chef.move(direction)
                

    def update(self):
        """ This is the pyxel method that gets executed in every iteration of
        the game (every frame). You need to put here all the code that has to
        be executed in every frame. Now it contains the logic to exit the
        program if Q key is pressed and to move the chef horizontally if an 
        arrow key is pressed."""
        # To exit the game


        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()
        # To move the chef
        if pyxel.btn(pyxel.KEY_LEFT):
            self.__move_chef(self.chef_lower,"left")#, self.width, self.height)
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.__move_chef(self.chef_lower,"right")#, self.width, self.height)
        if pyxel.btn(pyxel.KEY_UP):
            self.__move_chef(self.chef_lower,"up")#, self.width, self.height)
        if pyxel.btn(pyxel.KEY_DOWN):
            self.__move_chef(self.chef_lower,"down")#, self.width, self.height)

        if pyxel.btn(pyxel.KEY_A) and not self.chef_upper.colition:
            self.chef_upper.move("left")#, self.width, self.height)
        if pyxel.btn(pyxel.KEY_D) and not self.chef_upper.colition:
            self.chef_upper.move("right")#, self.width, self.height)
        if pyxel.btn(pyxel.KEY_W) and not self.chef_upper.colition:
            self.chef_upper.move("up")#, self.width, self.height)
        if pyxel.btn(pyxel.KEY_S) and not self.chef_upper.colition:
            self.chef_upper.move("down")#, self.width, self.height)

    def draw(self):
        """This is the pyxel method that gets executed in every iteration of
        the game (every frame). You need to put here all the code to draw the
        sprites of the game.
        """
        # Erasing the previous screen
        pyxel.cls(0)

        # Drawing the service board:
        # self.__service_board.draw(0,0)

        # This is how much vertical space the service board takes up

        pyxel.blt(0,0,*(1,0,0,192,176))

        # We draw all the squares with a double loop.
        # for r in range(len(self.__squares)):
        #     for s in range(len(self.__squares[r])):
        #         self.__squares[r][s].draw(s * self.data.get("width"), self.data.get("service_board_height") + r*self.data.get("height"))

        for i in self.data.get("layout"):
            square = Square(*i,self.data.get("squares"))
            square.draw()

        # Drawing the chef. Parameters of pyxel.blt are (x, y, sprite_tuple)
        # The * is used to unpack the sprite tuple
        pyxel.blt(self.chef_lower.x, self.chef_lower.y, *self.chef_lower.image,colkey=0)
        pyxel.blt(self.chef_upper.x, self.chef_upper.y, *self.chef_upper.image,colkey=0)
        # A text to show the position of the chef, parameters of
        # pyxel.text are (x, y, text, color)
        # pyxel.text(10, 10, f"({self.chef_lower.x}, {self.chef_lower.y})", 7)
        # pyxel.text(10, 20, f"({self.chef_upper.x}, {self.chef_upper.y})", 3)

        if pyxel.btn(pyxel.KEY_RSHIFT):
            pyxel.text(self.chef_lower.x,self.chef_lower.y-8, "ACTION", 7)
        if pyxel.btn(pyxel.KEY_LSHIFT):
            pyxel.text(self.chef_upper.x,self.chef_upper.y-8, "ACTION", 3)