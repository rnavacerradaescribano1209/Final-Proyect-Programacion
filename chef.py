# import random
# import json
from dish import Dish

class Chef:
    """ A first version of the Chef class for the final project. It just
    contains properties and setters. It may or not have a dish """
    def __init__(self, position:str,data:dict):
        """ Init method of the class
        :param position: the zone of the chef
        :param data: the dictionary with the json constants
        """
        self.__data = data

        if not isinstance (position,str):
            raise TypeError("The position must be an string")
        elif position.lower() not in ["upper","lower"]:
            raise ValueError ("The position has to be either upper or lower")
        else:
            self.__position = position.lower()

        # The chef starts in the middle of its zone
        start_x, start_y = self.__data["chef"]["start"][self.__position]
        self.x = start_x
        self.y = start_y
        
        # The initial sprite will be always the same, so no parameter is needed
        # In Pyxel the image is a tuple with the coordinates of the image in
        # the image bank.
        # The tuple is (image_bank, starting_x, starting_y, horizontal_size,
        # vertical_size)
        # It would be a good idea to make the sprite read-only, we will see how
        # to do it in next lectures
        # value = random.randint(0, 1)
        # if value == 1:
        #     self.has_dish = True
        # else:
        #     self.has_dish = False



        # if position=="upper":
        #     self.image = (0,0,0,16,16)

        # elif position == "lower":
        #     self.image = (0,0,16,16,16)

        self.__dish = None
        self.__direction = 'down'

    @property
    def x(self) -> int:
        return self.__x

    @property
    def y(self) -> int:
        return self.__y

    # @ property
    # def colition(self) -> bool:
    #     return self.__colition

    @property
    def dish(self) -> Dish|None:
        return self.__dish

    @property
    def direction(self) -> str:
        return self.__direction

    @property
    def image(self) -> tuple:
        '''The image of the chef depending on where he's looking and his zone'''
        return tuple(self.__data["chef"][self.__position][self.__direction])


    
    # @property
    # def data(self) -> int:
    #     return self.__data

    # @property
    # def image(self) -> tuple:
    #     return self.__image

    # @property
    # def has_dish(self) -> bool:
    #     return self.__has_dish

    @x.setter
    def x(self, x: int):
        if not isinstance(x, int):
            raise TypeError("The x position must be an int")
        elif x < 0:
            raise ValueError("The x cannot be negative")
        else:
            self.__x = x

    @y.setter
    def y(self, y: int):
        if not isinstance(y, int):
            raise TypeError("The y position must be an int")
        elif y < 0:
            raise ValueError("The y cannot be negative")
        else:
            self.__y = y

    @dish.setter
    def dish(self, value: (Dish|None)):
        if not isinstance(value, Dish|None):
            raise TypeError("The dish must be either a Dish object, or None")
        else:
            self.__dish = value

    @direction.setter
    def direction(self, value: str):
        if not isinstance(value, str):
            raise TypeError("The direction must be a str")
        elif value not in self.__data["chef"]["directions"]:
            raise ValueError(f"The direction must be in {list(self.__data['chef']['directions'])}")
        else:
            self.__direction = value

    # @data.setter
    # def data(self,data:dict):
    #     if not isinstance(data,dict):
    #         raise TypeError("Chef must recieve a dictionary")
    #     else:
    #         self.__data = dictionary

    # @image.setter
    # def image(self, image: tuple):
    #     if not isinstance(image, tuple):
    #         raise TypeError("The image must be a tuple with 5 elements")
    #     elif len(image) != 5:
    #         raise ValueError("The image must be a tuple with 5 elements")
    #     else:
    #         self.__image = image

    # @has_dish.setter
    # def has_dish(self, dish: bool):
    #     if not isinstance(dish, bool):
    #         raise TypeError("The has_dish attribute must be bool")
    #     else:
    #         self.__has_dish = dish

    def move(self, direction: str): #, board_x_size: int, board_y_size:int):
        """
        This is an example of how to move the chef horizontally. No obstacles
        in the board are considered.
        :param direction: a string which can be 'left' or 'right'
        :param board_x_size: the horizontal size of the board, to check the
         limits
        """

        # Checking the type and value of the parameters
        if not isinstance(direction, str):
            raise TypeError("The direction must be a string")
        # elif not isinstance(board_x_size, int):
        #     raise TypeError("The board_x_size must be an integer")
        # elif board_x_size < 1:
        #     raise ValueError("The board_x_size must be a positive integer")
        # elif board_y_size < 1:
        #     raise ValueError("The board_y_size must be a positive integer")
        elif direction.lower() not in self.__data["chef"]["directions"]:
            raise ValueError(f"The direction must be in {self.__data['chef']['directions']}")
        # We convert the direction to lower case to avoid problems with upper
        # case letters
        direction = direction.lower()
        # The (0, 0) position of the chef is the top left corner of the
        # sprite. We can move the chef to the right if the rightmost
        # x-coordinate of the chef is less than the board size. It will be
        # the x-coordinate of the chef plus the width of the sprite. The
        if direction == "right" and self.x + self.image[3] < self.__data["screen"]["width"]:
            self.x += 1
            # self.image = self.__data[self.__position][0]
        # We can move the chef to the left if its x-coordinate is > 0
        elif direction == "left" and self.x > 0:
            self.x -= 1
            # self.image = self.__data[self.__position][1]
        elif direction == "up" and self.y > self.__data["screen"]["service_board_height"]:
            self.y -= 1
            # self.image = self.__data[self.__position][2]
        elif direction == "down" and self.y + self.image[4] < self.__data["screen"]["height"]:
            self.y += 1
            # self.image = self.__data[self.__position][3]
        
    # def act(self):
    #     '''This method changes the state of the acting attribute'''
    #     self.acting = not self.acting

    def facing_square(self) -> tuple:
        '''Calculates which are the coords of the square the chef is looking at
        :return: a tuple (x,y) with the coords of the square (left-upper corner)'''
        tile = self.__data["screen"]["tile_size"]
        #Calculating the center of the chef because it's the best approx of the square he's in
        center_x = self.x + self.image[3]//2
        center_y = self.y + self.image[4]//2
        if self.direction == 'up':
            center_y -= tile
        elif self.direction == 'down':
            center_y += tile
        elif self.direction == 'right':
            center_x += tile
        elif self.direction == 'left': 
            center_x -= tile

        square_x = (center_x//tile)*tile
        square_y = (center_y//tile)*tile

        return (square_x, square_y)

    def reset(self):
        '''This is the method invoked when a new game starts.
        The chef will be in the middle of the zone, empty-handed and looking down'''
        start_x, start_y = self.__data["chef"]["start"][self.__position]
        self.x = start_x
        self.y = start_y
        self.__direction = "down"
        self.__dish = None


    # def __str__(self)-> str:
    #     if self.has_dish:
    #         holding = 'holding'
    #     else:
    #         holding = 'not holding'