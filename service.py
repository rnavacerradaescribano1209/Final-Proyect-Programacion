from dish import Dish

class Service:
    '''This is the class used to store the state of the game'''
    def __init__(self, data:dict):
        '''This is the init method of the Service class
        :param data: the dict used to access the constants in the json'''
        self.__data = data

        # The game always starts in level 1
        self.__level = 1
        self.__score = 0
        self.__failures = 0

        # This is to keep track of the time passed
        self.__frames = 0

        # The list of orders
        self.__orders = []

    @property
    def level(self) -> int:
        '''This returns the current level'''
        return self.__level

    @property
    def score(self) -> int:
        '''This returns the score of current level'''
        return self.__score

    @property
    def failures(self) -> int:
        '''This returns the failures in the current level'''
        return self.__failures

    @property
    def time_left(self) -> int:
        '''This returns the seconds left in the current level'''
        game = self.__data["game"]
        return game["service_time"] - self.__frames // game["fps"]

    @property
    def is_over(self) -> bool:
        '''This returns whether the time has run out'''
        return self.time_left <= 0

    @property
    def is_game_over(self) -> bool:
        '''This returns whether the max number of failures have been reached'''
        return self.__failures >= self.__data["game"]["mistakes"]

    def update(self):
        '''This method is called in every frame'''
        # We stop counting when the time is over, so time_left never goes below 0
        if not self.is_over:
            self.__frames += 1

        # CREATION OF NEW ORDERS AND COUNTDOWN

    def deliver(self, dish:Dish):
        '''This method is invoked when a dish is handed in the delivery station
        If it matches an order the order will be removed and points added
        If not, it adds a failure
        If there are several matching orders, the one with less time left will be completed
        :param dish: the dish that was handed in'''
        matching = None
        # Looking for the most urgent order
        for order in self.__orders:
            if order.recipe_name == dish.preparation:
                if matching is None or order.time_left <= matching.time_left:
                    matching = order

        if matching is None:
            # No matching recipe
            self.__failures += 1
        else:
            self.__score += matching.points
            self.__orders.remove(matching)

    def lose_order(self, order):
        '''This method will be invoked when the time for an order runs out
        It substracts the corresponding points and adds a penalty
        :param order: the order lost'''
        self.__score -= order.penalty
        # The score cannot be negative
        if self.__score < 0:
            self.__score = 0
        self.__failures += 1
        self.__orders.remove(order)

    def next_level(self):
        '''This is the method invoked to start a new level
        The score and failures are kept. The remaining orders are deleted (not failures)'''
        self.__level += 1
        self.__frames = 0
        self.__orders = []
