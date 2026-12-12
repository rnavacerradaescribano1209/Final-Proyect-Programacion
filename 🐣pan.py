from station import Station
from dish import Dish

class Pan(Station):
    """
    This is the Station subclass for the pan.
    When a chef with a dish interacts it makes the content of the dish fried.
    """

    def __init__(self, x:int, y:int, data:dict):
        """
        This is the init method of the Worktop subclass.
        :param x: the x coordinates of the worktop
        :param y: the y coordinates of the worktop
        :param __content: the ingredients being fried
        :param dictionary: used to access the json constant [🍐 REMOVE IF NECESARY]
        """ 
        super().__init__("worktop", x, y, data)
        # The pan always starts empty
        self.__content = None
        self.__data = data