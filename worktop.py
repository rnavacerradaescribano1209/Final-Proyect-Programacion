from station import Station
from dish import Dish

class Worktop(Station):
    """
    This is the Station subclass for the worktops (also used as hand-over surfaces).
    Each worktop can hold one dish and the chef is able to come and pick it.
    """

    def __init__(self, x:int, y:int, data:dict):
        """
        This is the init method of the Worktop subclass.
        :param x: the x coordinates of the worktop
        :param y: the y coordinates of the worktop
        :param dictionary: used to access the json constant [🍐 REMOVE IF NECESARY]
        """ 
        super().__init__("worktop", x, y, data)
        # A worktop always starts empty
        self.__dish = None
        self.__data = data

    @property
    def dish(self) -> Dish|None:
        """This returns the dish on the worktop, or None if it is empty"""
        return self.__dish

    def chef_acts(self, dish: Dish|None) -> (Dish|None):
        """
        This is the inherited method invoked when a chef acts on the worktop.
        :param dish: the dish the chef carries, or None if he is empty-handed
        """
        if not isinstance(dish, Dish|None):
            raise TypeError("The worktop can only hold a dish")
        # Case 1: empty-handed chef + dish on the worktop -> the chef picks it up
        elif dish == None and self.__dish != None:
            dish = self.__dish
            self.__dish = None
        # Case 2: chef with a dish (empty or full) + empty worktop -> he leaves it
        elif dish != None and self.__dish == None:
            self.__dish = dish
            dish = None
        # Case 3: chef with ingredients + dish on the worktop -> he pours them into it
        # Only loose ingredients are poured, never a finished preparation
        elif (dish != None and len(dish.ingredients) > 0
              and dish.preparation == None and self.__dish.preparation == None
              and not self.__dish.dirty):
            for ingredient in dish.ingredients:
                self.__dish.fill(ingredient)
            dish.empty()
        # Any other case: nothing happens and the chef keeps what he had
        return dish

    def draw(self):
        """This method draws the worktop and the dish on it, if there is one"""
        super().draw()
        if self.__dish != None:
            self.__dish.draw(self.x, self.y)

    def reset(self):
        '''This is the method which will be invoked when a new game starts'''
        self.__dish = None