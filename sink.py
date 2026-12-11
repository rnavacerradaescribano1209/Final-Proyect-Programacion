from station import Station
from dish import Dish

class Sink(Station):
    '''This is the Station subclass which contains the sink'''
    def __init__(self, x:int, y:int, dictionary:dict):
        '''This is the init method of the Sink subclass
        :param x: the x coord of the sink
        :param y: the y coord of the sink
        :param dictionary: used to access the json constants'''
        super().__init__('sink',x,y,dictionary)

    def chef_acts(self, dish: (Dish|None)) -> Dish|None:
        '''This is the inherited method which will be invoked when the chef uses the sink
        in order to clean a dirty dish
        :param dish: the dish the chef carries, or None if he doesn't carry anything
        :return: a clean dish, or None if the chef didn't carry anything'''
        if not isinstance(dish,( Dish|None)):
            raise TypeError("The object to be cleaned must be a dish")
        elif isinstance(dish, Dish) and dish.dirty:
            dish.dirty = False
        return dish