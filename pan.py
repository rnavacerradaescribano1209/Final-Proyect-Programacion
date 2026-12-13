from station import Station
from dish import Dish
from ingredients import Ingredient

class Pan(Station):
    '''This is the Station subclass for the pan, in the lower zone.
    It keeps the ingredients of a dish and processes them: if they form a recipe
    of the pan they become that preparation, and if not they get cooked anyway.
    Everything is taken out together with an empty dish.'''

    def __init__(self, x:int, y:int, dictionary:dict, recipes:list):
        '''This is the init method of the Pan subclass.
        :param x: the x coord of the pan
        :param y: the y coord of the pan
        :param dictionary: used to access the json constants'''
        super().__init__('pan', x, y, dictionary)
        # The ingredients inside the pan. It always starts empty
        self.__ingredients = []
        # The name of the recipe made in the pan, or None if there is no recipe
        self.__preparation = None
        # The list of recipes, to check whether the ingredients form one of them
        self.__recipes = recipes

    @property
    def ingredients(self) -> list:
        '''This returns a copy of the list of ingredients inside the pan'''
        return list(self.__ingredients)

    @property
    def preparation(self) -> str|None:
        '''This returns the recipe made in the pan, or None if there is no recipe'''
        return self.__preparation

    @property
    def is_empty(self) -> bool:
        '''This returns whether the pan has nothing inside'''
        return len(self.__ingredients) == 0 and self.__preparation == None

    def chef_acts(self, dish: Dish|None) -> (Dish|None):
        '''This is the inherited method invoked when a chef acts on the pan.
        :param dish: the dish the chef carries, or None if he is empty-handed
        :return: what the chef carries after acting (always the same dish he brought)'''
        if not isinstance(dish, Dish|None):
            raise TypeError("The pan can only be used with a dish")
        # Case 1: dish with loose ingredients + empty pan -> everything goes in to be cooked
        elif (dish != None and len(dish.ingredients) > 0 and dish.preparation == None
              and self.is_empty):
            for ingredient in dish.ingredients:
                self.__ingredients.append(ingredient)
            dish.empty()
            self.__process_all()
        # Case 2: empty dish + something inside -> the chef takes everything out
        # The dish must be clean to take anything out
        elif dish != None and dish.is_empty and not dish.dirty and not self.is_empty:
            self.__take_out(dish)
        # Any other case: nothing happens and the chef keeps what he had
        return dish

    def __process_all(self):
        '''This private method processes what is inside the pan.
        If it forms a recipe of the pan, it becomes that preparation.
        If not, every ingredient gets cooked anyway.'''
        recipe = self.__find_recipe()
        if recipe != None:
            # The ingredients are used up in the preparation
            self.__preparation = recipe
            self.__ingredients = []
        else:
            for ingredient in self.__ingredients:
                # Cooking does not change whether it is whole, chopped or blended
                ingredient.raw = False

    def __take_out(self, dish: Dish):
        '''This private method puts everything inside the pan into an empty dish
        :param dish: the empty dish of the chef'''
        if self.__preparation != None:
            dish.preparation = self.__preparation
        else:
            for ingredient in self.__ingredients:
                dish.fill(ingredient)
        # The pan is left empty
        self.reset()

    def __find_recipe(self) -> str|None:
        '''This private method will look for a recipe of the pan made with the ingredients inside.
        BLOCK 3: for now it always returns None, so no recipe is ever made.
        :return: the name of the recipe, or None if there is no recipe'''
        result = None
        # We look for a recipe of this equipment made exactly with the ingredients inside
        for recipe in self.__recipes:
            if recipe.matches(self.__ingredients, self.value):
                result = recipe.name
        return result

    def draw(self):
        '''This method draws the pan and the ingredients inside it'''
        super().draw()
        for ingredient in self.__ingredients:
            ingredient.draw(self.x, self.y)

    def reset(self):
        '''This is the method which will be invoked when a new game starts'''
        self.__ingredients = []
        self.__preparation = None
