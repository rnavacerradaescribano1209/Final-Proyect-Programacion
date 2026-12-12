from station import Station
from dish import Dish

class Blender(Station):
    """
    This is the Station subclass for the blender
    When a chef with a dish interacts it makes the content of the dish blended
    """

    def __init__(self, x:int, y:int, data:dict):
        """
        This is the init method of the Blender subclass.
        :param x: the x coordinates of the worktop
        :param y: the y coordinates of the worktop
        :param __content: the ingredients being blended
        :param dictionary: used to access the json constant [🍐 REMOVE IF NECESARY]
        """ 
        super().__init__("worktop", x, y, data)
        # The blender always starts empty
        self.__content = None
        self.__data = data