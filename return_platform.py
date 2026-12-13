from station import Station
from dish import Dish

class ReturnPlatform(Station):
    '''
    This is the Station subclass for the return platform (dish cycle).
    Every dish handed in at the server comes back here dirty some time later,
    and the chef can pick it up to wash it at the sink.
    '''

    def __init__(self, x:int, y:int, dictionary:dict):
        '''
        This is the init method of the ReturnPlatform subclass.
        We create three lists of the dishes that must be washed and are on their way to come back:
        one that tracks the dishes, another that keeps the time for each one and a last that contains all dishes that have come back
        :param x: the x coord of the return platform
        :param y: the y coord of the return platform
        :param dictionary: used to access the json constants
        '''
        super().__init__('return_platform', x, y, dictionary)
        # Dishes that were served and are still on their way back
        self.__coming_back = []
        # Frames left for each of those dishes (same order as __coming_back)
        self.__frames_left = []
        # Dirty dishes already on the platform, waiting for a chef
        self.__dishes = []

    # @property
    # def dishes_waiting(self) -> int:
    #     '''This returns how many dirty dishes are on the platform'''
    #     return len(self.__dishes)

    def send_back(self, dish: Dish):
        '''
        This method is invoked by the server when a dish is handed in
        The dish is emptied, gets dirty and starts its way back
        :param dish: the dish that was handed in and is now waiting to come back
        '''
        if not isinstance(dish, Dish):
            raise TypeError("Only dishes can be sent back")
        dish.empty()
        dish.dirty = True
        self.__coming_back.append(dish)
        self.__frames_left.append(self.dictionary["dish_dispenser"]["return_time"] * self.dictionary["game"]["fps"])

    def update(self):
        '''
        This method is invoked every frame.
        It counts down the dishes on their way back and puts on the platform the first one whose time is over'''
        for i in range(len(self.__frames_left)):
            self.__frames_left[i] -= 1
        # Every dish takes the same time, so the first one is always the next to arrive
        if len(self.__frames_left) > 0 and self.__frames_left[0] <= 0:
            self.__dishes.append(self.__coming_back[0])
            self.__coming_back = self.__coming_back[1:] #This removes the first element of the list, since it's the first to go.
            self.__frames_left = self.__frames_left[1:]

    def chef_acts(self, dish: Dish|None) -> (Dish|None):
        '''
        This is the inherited method invoked when a chef acts on the return platform.
        An empty-handed chef picks up one dirty dish, if there is any.
        :param dish: the dish the chef carries, or None if he is empty-handed
        :return: what the chef carries after acting
        '''
        if not isinstance(dish, Dish|None):
            raise TypeError("The return platform can only be used with a dish")
        elif dish == None and len(self.__dishes) > 0:
            dish = self.__dishes[0]
            self.__dishes = self.__dishes[1:] #This removes the first dish of the stack
        return dish

    def draw(self):
        '''
        This method draws the platform and, on top, a dirty dish if there is one waiting
        '''
        super().draw()
        if len(self.__dishes) > 0:
            self.__dishes[0].draw(self.x, self.y)

    def reset(self):
        '''
        This method empties the platform when a new level starts
        '''
        self.__coming_back = []
        self.__frames_left = []
        self.__dishes = []
