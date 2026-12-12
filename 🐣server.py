from station import Station
from dish import Dish

class Server(Station):
    """
    This is the Station subclass for the server.
    When a chef aproaches carrying a dish and serves it, it will score points if the dish is a recepy on the service board and it's correctly prepared
    Otherwise it will recieve a failure.
    """

    def __init__(self, x:int, y:int, data:dict):
        """
        This is the init method of the Server subclass.
        :param x: the x coordinates of the worktop
        :param y: the y coordinates of the worktop
        :paran __dish: the dish being served.
        :param dictionary: used to access the json constant [🍐 REMOVE IF NECESARY]
        """ 
        super().__init__("server", x, y, data)
        # The server always starts empty
        self.__dish = None
        self.__data = data