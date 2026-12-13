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
        
    def chef_acts(self, dish: (Dish|None)) -> (Dish | None):
        '''This method will be invoked when a chef acts on a station. If it is not implemented in said class, 
        an error will be raised.
        :param dish: the dish the chef carries, or nothing if he's empty-handed
        :return: the dish the chef will carry after acting, or nothing'''
        raise ValueError('This method must be implemented in the class')

    def reset(self):
        '''This is the method which will be invoked when a new game level starts
        Right now it does nothing but each subclass will override it, if appropriate.'''