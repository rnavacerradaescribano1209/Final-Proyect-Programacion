# We need to divide the worktops based on their functionality.
# For that we first need a mother class for all the stations.
from dish import Dish
from square import Square

class Station(Square):

    '''This is the Square subclass that corresponds to the mother class of the stations of the game.
    It adds the chef_act method'''

    def __init__(self, value:str, x:int, y:int, dictionary:dict):
        '''This is the init method of the Station class. 
        :param value: the type of square
        :param x: the x coord of the station
        :param y: the y coord of the station
        :param dictionary: used to access the json constants.'''
        super().__init__(value, x, y, dictionary)

    # @property
    # def x(self) -> int:
    #     '''This returns the x coordinate of the station'''
    #     return self.__x

    # @property
    # def y(self) -> int:
    #     '''This returns the y coordinate of the station'''
    #     return self.__y

    # @property
    # def dictionary(self)-> dict:
    #     '''This returns the dictionary which contains the json constants'''
    #     return self.__dict

    # @x.setter
    # def x(self, value:int):
    #     '''We use this setter to control the values of x'''
    #     if not isinstance(value,int):
    #         raise TypeError("The x coord must be an int.")
    #     elif value<0 or (value+self.__dict['width'])>self.__dict['board_width']:
    #         raise ValueError("The x coordinate must be within the board limits.")
    #     else:
    #         self.__x = value

    # @y.setter
    # def y(self, value:int):
    #     '''We use this setter to control the values of y'''
    #     if not isinstance(value,int):
    #         raise TypeError("The y coord must be an int.")
    #     elif value<self.__dict['service_board_height'] or (value+self.__dict['height'])>self.__dict['board_height']:
    #         # The height cannot be smaller than the service board height 
    #         raise ValueError("The y coordinate must be within the board limits.")
    #     else:
    #         self.__y = value

    def chef_acts(self, dish: (Dish|None)) -> (Dish | None):
        '''This method will be invoked when a chef acts on a station. If it is not implemented in said class, 
        an error will be raised.
        :param dish: the dish the chef carries, or nothing if he's empty-handed
        :return: the dish the chef will carry after acting, or nothing'''
        raise ValueError('This method must be implemented in the class')

    def reset(self):
        '''This is the method which will be invoked when a new game level starts
        Right now it does nothing but each subclass will override it, if appropriate.'''