# Importing the pyxel library
import pyxel
# Importing the Chef class to be able to use it in the Board class
from chef import Chef
from square import Square
from bin import Bin
from cutting_board import CuttingBoard
from dish_dispenser import DishDispenser
from ingredient_dispenser import IngredientDispenser
from sink import Sink
from station import Station
from worktop import Worktop
from blender import Blender
from pan import Pan
from server import Server
from service import Service
from recipe import Recipe
from return_platform import ReturnPlatform

import json


class Board:
    """This class contains a simple board"""
    
    def __init__(self, file_name:str ):
        """ Method that creates the board.
        :param file_name: The name of the file we are importing our constants from
        The __squares atribute is a list containing the Squares or worktops in the kitchen
        """

        with open (file_name, "r") as file:
            self.__data = json.load(file)

        # Setting the attributes
        self.width = self.__data["screen"]["width"]
        self.height = self.__data["screen"]["height"]

        # We create the recipes once, and every station that needs them gets the same list
        self.__recipes = []
        for i in self.__data["recipes_info"]:
            self.__recipes.append(Recipe(i, self.__data))

        self.__service = Service(self.__data, self.__recipes)

        # The return platform is created before the squares because the server needs it to know where to send the dirty dishes
        self.__return_platform = None
        for i in self.__data["layout"]:
            if i[0] == 'return_platform':
                self.__return_platform = ReturnPlatform(i[1], i[2], self.__data)

        # We create an emptylist that we will fill with all of our Square objects
        self.__squares = []
        for i in self.__data["layout"]:
            self.__squares.append(self.__create_square(*i))

        # We create a dictionary to find quickly which station the chef is facing
        # If the square is not a station it doesn't do anything
        self.__stations = {}
        for square in self.__squares:
            if isinstance(square, Station):
                self.__stations[(square.x, square.y)] = square

        # Each chef reads their initial position from the json
        self.chef_lower = Chef("lower", self.__data)
        self.chef_upper = Chef("upper", self.__data)

        # Initializing pyxel
        pyxel.init(self.width, self.height, title=self.__data["screen"]["title"],
                   display_scale=self.__data["screen"]["display_scale"])
        # Loading the pyxres file with the images
        pyxel.load(self.__data["screen"]["sprite_file"])
        # Running the game, this will call the update and draw methods in every
        # frame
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

    def __create_square(self, name:str, x:int, y:int) -> Square:
        '''This is the private method which tells the program which type is the square
        :param name: the name of the square
        :param x: the x coord of the square
        :param y: the y coord of the square
        :return: the type of square'''
        if name == 'bin':
            result = Bin(x,y,self.__data)
        elif name == 'sink':
            result = Sink(x,y,self.__data)
        elif name == 'cutting_board':
            result = CuttingBoard(x,y,self.__data)
        elif name == 'plates':
            result = DishDispenser(x,y,self.__data)
        elif name[-4:] == '_box':
            result = IngredientDispenser(x,y,self.__data,name[:-4])
        elif name == 'worktop':
            result = Worktop(x,y,self.__data)
        elif name == 'blender':
            result = Blender(x,y,self.__data,self.__recipes)
        elif name == 'pan':
            result = Pan(x,y,self.__data,self.__recipes)
        elif name == 'server':
            result = Server(x,y,self.__data,self.__service,self.__return_platform)
        elif name == 'return_platform':
            result = self.__return_platform #Created separately from the other squares
        else:
            result = Square(name,x,y,self.__data)
        return result

    def __blocked(self, chef, direction: str) -> bool:
        """
        True if moving the chef one pixel in that direction would overlap any square
        :param chef: the chef that's moving
        :param direction: the direction in wich the cheff is moving
        dx and dy are the direction in wich the chef will be moving according to the direction it's headed
        nx and ny (short for new x and y) are the expected position of the chef once it has moved one pyxel in the said direction
        w and h are the parameters needed for ouroverlap method: the width and height of the chef moving
        We use a for loop to check if this new position would overlap with any square in our kitchen
        """
        dx, dy = {"left": (-1, 0), "right": (1, 0),
                "up": (0, -1), "down": (0, 1)}[direction]
        nx, ny = chef.x + dx, chef.y + dy
        w, h = chef.image[3], chef.image[4]
        overlaping = False
        for sq in self.__squares:
            if sq.overlaps(nx, ny, w, h):
                overlaping = True
        return overlaping            

    def __move_chef(self, chef, direction: str):
        """
        We add a layer to our move method so the cheff can only move in a given direction if it isn't blocked
        If it isn't blocked, the usual move method plays
        The chef always turns towards the pointed direction, even if he can't move forward
        """
        chef.direction = direction
        if not self.__blocked(chef, direction):
            chef.move(direction)

    def __chef_action(self, chef: Chef):
        '''This is the private method called when we press the action key
        It finds the station the chef is facing and acts on it.
        :param chef: the chef that acted'''
        coords = chef.facing_square()
        # If the chef wasn't facing a station, it does nothing
        if coords in self.__stations:
            station = self.__stations[coords]
        # The station does what it is supposed to depending on its typeç
            chef.dish = station.chef_acts(chef.dish)

    def frames_to_fulltime (self, seconds:int):
        """
        This method takes any ammount of seconds and formats it into seconds and minutes
        """
        if seconds % 60 < 10:
            s = "0"+str(seconds % 60)
        else:
            s = str(seconds % 60)
        m = str(seconds // 60)
        return(m,s)             

    def update(self):
        """ This is the pyxel method that gets executed in every iteration of
        the game (every frame). It contains the logic to exit the
        program if Q key is pressed and the restart of the game once it ends, or the __play method otherwise"""
        # To exit the game
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()
        # The restart of the game once the time is over
        if not self.__service.is_game_over:
            if self.__service.is_over:
                if pyxel.btnp(pyxel.KEY_RETURN):
                    self.__start_next_level()
            else:
                self.__play()

    def __play(self):
        '''This is the method invoked while the game is being played'''
        # To move the chef
        # We change the previous move method of the chef class by the new __move_chef that takes into account if the chef is coliding with anything
        if pyxel.btn(pyxel.KEY_LEFT):
            self.__move_chef(self.chef_lower,"left")
        if pyxel.btn(pyxel.KEY_RIGHT):
            self.__move_chef(self.chef_lower,"right")
        if pyxel.btn(pyxel.KEY_UP):
            self.__move_chef(self.chef_lower,"up")
        if pyxel.btn(pyxel.KEY_DOWN):
            self.__move_chef(self.chef_lower,"down")

        if pyxel.btn(pyxel.KEY_A):
            self.__move_chef(self.chef_upper,"left")
        if pyxel.btn(pyxel.KEY_D):
            self.__move_chef(self.chef_upper,"right")
        if pyxel.btn(pyxel.KEY_W):
            self.__move_chef(self.chef_upper,"up")
        if pyxel.btn(pyxel.KEY_S):
            self.__move_chef(self.chef_upper,"down")

        # Action keys
        if pyxel.btnp(pyxel.KEY_LSHIFT):
            self.__chef_action(self.chef_upper)
        if pyxel.btnp(pyxel.KEY_RSHIFT):
                    self.__chef_action(self.chef_lower)

        # The game advances 1 frame
        self.__service.update()
        self.__return_platform.update()

    def __start_next_level(self):
        '''This method starts the new level'''
        self.__service.next_level()
        # Every station is empties
        for station in self.__stations:
            self.__stations[station].reset()
        for chef in (self.chef_lower, self.chef_upper):
            chef.reset()

    def draw(self):
        """This is the pyxel method that gets executed in every iteration of
        the game (every frame). You need to put here all the code to draw the
        sprites of the game.
        """
        # Erasing the previous screen
        pyxel.cls(0)

        # This is how much vertical space the service board takes up
        pyxel.blt(0,0,*self.__data["interface"]["background"])

        # We draw all the squares
        for square in self.__squares:
            square.draw()

        # Drawing the dish
        # We displace the dish a little so it won't be on the chef's face
        for chef in (self.chef_lower, self.chef_upper):
            if chef.dish is not None:
                dis_x, dis_y = self.__data["chef"]["dish_displacement"][chef.direction]
                chef.dish.draw(chef.x + dis_x, chef.y + dis_y)

        # Drawing the chef. Parameters of pyxel.blt are (x, y, sprite_tuple)
        # The * is used to unpack the sprite tuple
        pyxel.blt(self.chef_lower.x, self.chef_lower.y, *self.chef_lower.image,colkey=self.__data["transparent_color"])
        pyxel.blt(self.chef_upper.x, self.chef_upper.y, *self.chef_upper.image,colkey=self.__data["transparent_color"])


        # We take the time left from the service, which is the one that controls the level
        minutes, seconds = self.frames_to_fulltime(self.__service.time_left)
        interface = self.__data["interface"]
        pyxel.blt(*interface["timer"]["position"],*interface["timer"]["image"],colkey=self.__data["transparent_color"])
        pyxel.text(*interface["timer"]["text_pos"], minutes + ":" + seconds, interface["timer"]["text_colour"])

        # Scores and failures

        pyxel.blt(*interface["score"]["position"],*interface["score"]["image"],colkey=self.__data["transparent_color"])

        pyxel.text(*interface["score"]["text_pos"], "pts: " + str(self.__service.score),interface["score"]["text_colour"])
        pyxel.text(*interface["failures"]["text_pos"], "FAILS: " + str(self.__service.failures),interface["failures"]["text_colour"])
        
        # The tickets of the orders waiting
        self.__service.draw()

        # Message when the game is stopped
        message = interface["messages"]
        if self.__service.is_game_over:
            self.__draw_message(message["game_over"])
        elif self.__service.is_over:
            self.__draw_message(message["level_end"])

    def __draw_message(self, text: str):
        '''This private method draws a message centred on the screen, over a black box
        that sticks out box_margin pixels on every side of the text.
        :param text: the message to draw'''
        message = self.__data["interface"]["messages"]
        # Each character is char_width pixels wide and there is a gap between two characters
        text_width = len(text) * message["char_width"] + (len(text) - 1) * message["char_gap"]
        text_height = message["char_height"]
        # The text is centred on the screen
        x = (self.width - text_width) // 2
        y = (self.height - text_height) // 2
        # The black box behind it, bigger than the text by the margin on each side
        # (no transparent colour here, otherwise the black box would not be drawn)
        margin = message["box_margin"]
        pyxel.blt(x - margin, y - margin, *message["box_image"],
                  text_width + 2 * margin, text_height + 2 * margin)
        pyxel.text(x, y, text, message["text_colour"])