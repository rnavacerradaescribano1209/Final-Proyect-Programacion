from station import Station
from dish import Dish
from service import Service
from return_platform import ReturnPlatform

class Server(Station):
    """
    This is the Station subclass for the server.
    When a chef aproaches carrying a dish and serves it, it will score points if the dish is a recepy on the service board and it's correctly prepared
    Otherwise it will recieve a failure.
    """

    def __init__(self, x: int, y: int, dictionary: dict, service: Service, return_platform: ReturnPlatform):
        '''
        This is the init method of the Server subclass.
        :param x: the x coord of the delivery counter
        :param y: the y coord of the delivery counter
        :param dictionary: used to access the json constants
        :param service: the service, which checks the orders and keeps the score
        :param return_platform: where the dish comes back dirty after being served in case there's more than one
        '''
        super().__init__('server', x, y, dictionary)
        self.__service = service
        self.__return_platform = return_platform

    def chef_acts(self, dish: Dish | None) -> (Dish | None):
        '''This inherited method hands in the dish when the chef acts on the delivery counter.
        Only a full dish can be handed in, and it always disappears.
        :param dish: the dish the chef carries, or None if he is empty-handed
        :return: None if the dish was handed in, or the same dish otherwise'''
        if not isinstance(dish, Dish | None):
            raise TypeError("Only dishes can be handed in")
        elif isinstance(dish, Dish) and not dish.is_empty:
            self.__service.deliver(dish)
            # The dish leaves the chef's hands in both cases (order completed or failure)
            # and comes back dirty to the return platform some time later
            self.__return_platform.send_back(dish)
            dish = None
        return dish