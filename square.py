import pyxel
# import json

# Creating a class called Square, which will represent a square of the board. 
class Square:
    '''This class contains the squares of the board.'''

    def __init__(self, value: str, x:int, y:int, dictionary:dict):
        ''' The init method of the class.
        :param value: the squares can either be part of the service board, floor, worktop, hand-over worktops,
        wall, ingredients boxes, blender, server, bin, cutting board, pan, plates, or return platform
        :param x: the x position of the upper left corner of the square
        :param y: the y position of the upper left corner of the square
        :param dictionary: the dictionary that contains the constants
        '''
        if not isinstance(dictionary, dict):
            raise TypeError("Dict must be a dictionary")
        else:
            self.__dict = dictionary

        if not isinstance(value, str):
            raise TypeError("The value of square must be a string.")
        elif value.lower() not in self.__dict['squares']["images"]:
            raise ValueError("The value must be " + str(tuple(self.__dict['squares']["images"])))
        else:
            self.__value = value.lower()

        # self.is_active = False

        self.x = x
        self.y = y

    @property
    def value(self) -> str:
        '''This method will return the value of value.
        :return: the type of square'''
        return self.__value

    @property
    def x(self) -> int: 
        '''This property returns the x coord of the square'''
        return self.__x
    @property
    def y(self) -> int: 
        '''This property returns the y coord of the square'''
        return self.__y

    @x.setter
    def x(self, value:int):
        '''We use this setter to control the values of x'''
        if not isinstance(value,int):
            raise TypeError("The x coord must be an int.")
        elif value<0 or (value+self.__dict['squares']['width'])>self.__dict['squares']['board_width']:
            raise ValueError("The x coordinate must be within the board limits.")
        else:
            self.__x = value

    @y.setter
    def y(self, value:int):
        '''We use this setter to control the values of y'''
        if not isinstance(value,int):
            raise TypeError("The y coord must be an int.")
        elif value<self.__dict['squares']['service_board_height'] or (value+self.__dict['squares']['height'])>self.__dict['squares']['board_height']:
            # The height cannot be smaller than the service board height 
            raise ValueError("The y coordinate must be within the board limits.")
        else:
            self.__y = value

    @property
    def dictionary(self) -> dict:
        '''This property returns the constant dictionary.
        It's a read-only in order for the subclasses to use it.'''
        return self.__dict

    # @dictionary.setter
    # def dictionary(self,dictionary:dict):
    #     if not isinstance(dictionary,dict):
    #         raise TypeError("Square must recieve a dictionary")
    #     else:
    #         self.__dict = dictionary

    def overlaps(self, x: int, y: int, w: int, h: int) -> bool:
        """
        True if the rectangle (x, y, w, h) overlaps this square
        :param x, y: the coordinates for the upper left corner of the chef that will be coliding
        :param w, h: the width and height of the chef
        We check if any of the borders of the chef are inside the Square
        """
        return (x < self.x + self.__dict['squares']["width"] and x + w > self.x and
                y < self.y + self.__dict['squares']["height"] and y + h > self.y)

    def __str__(self) -> str:
        '''We invoke this method in order to make sure we are working with the right square, 
        although it's not essential here.
        :return: the type of the square'''
        return self.value

    def __repr__(self) -> str:
        '''We invoke the method to show the name we want when it is written in the interpreter.
        :return: again, the type of the square'''
        return self.__str__()

    def __eq__(self, other) -> bool:
        '''We invoke this method to compare two objects of the class Square.
        In addition to self it must receive the other object. 
        It must return True or False.
        :param other: the second square we want to compare the first one with
        :return: whether the squares are equal or not. 
        In case they are not both Square objects, it will return NotImplemented.'''
        if isinstance(other, Square):
            return (self.value == other.value)
        else:
            return NotImplemented

    def draw(self):
        '''This is the pyxel method that draws the square.
        In this case, we are drawing the squares.'''
        # Unpacking the tuple
        # bank, u, v, width, height = self.__dict['squares']["images"][self.value]
        # pyxel.blt(x, y, bank, u, v, width, height)
        bank, u, v, width, height = self.__dict['squares']["images"][self.value]
        pyxel.blt(self.x, self.y, bank, u, v, width, height)