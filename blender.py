from station import Station
from dish import Dish
from ingredients import Ingredient

class Blender(Station):
    '''This is the Station subclass for the blender, in the upper zone.
    It keeps the ingredients of a dish and processes them: if they form a recipe
    of the blender they become that preparation, and if not they get blended anyway.
    Everything is taken out together with an empty dish.'''

    def __init__(self, x:int, y:int, dictionary:dict, recipes:list):
        '''This is the init method of the Blender subclass.
        :param x: the x coord of the blender
        :param y: the y coord of the blender
        :param dictionary: used to access the json constants'''
        super().__init__('blender', x, y, dictionary)
        # The ingredients inside the blender. It always starts empty
        self.__ingredients = []
        # The name of the recipe made in the blender, or None if there is no recipe
        self.__preparation = None
        # The list of recipes, to check whether the ingredients form one of them
        self.__recipes = recipes

    @property
    def ingredients(self) -> list:
        '''This returns a copy of the list of ingredients inside the blender'''
        return list(self.__ingredients)

    @property
    def preparation(self) -> str|None:
        '''This returns the recipe made in the blender, or None if there is no recipe'''
        return self.__preparation

    @property
    def is_empty(self) -> bool:
        '''This returns whether the blender has nothing inside'''
        return len(self.__ingredients) == 0 and self.__preparation == None

    def chef_acts(self, dish: Dish|None) -> (Dish|None):
        '''This is the inherited method invoked when a chef acts on the blender.
        :param dish: the dish the chef carries, or None if he is empty-handed
        :return: what the chef carries after acting (always the same dish he brought)'''
        if not isinstance(dish, Dish|None):
            raise TypeError("The blender can only be used with a dish")
        # Case 1: dish with loose ingredients + empty blender -> everything goes in to be blended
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
        '''This private method processes what is inside the blender.
        If it forms a recipe of the blender, it becomes that preparation.
        If not, every ingredient gets blended anyway.'''
        recipe = self.__find_recipe()
        if recipe != None:
            # The ingredients are used up in the preparation
            self.__preparation = recipe
            self.__ingredients = []
        else:
            for ingredient in self.__ingredients:
                self.__blend(ingredient)

    def __blend(self, ingredient: Ingredient):
        '''This private method blends one ingredient
        :param ingredient: the ingredient to blend'''
        # Whole, chopped and blended are three states of the same thing,
        # so a chopped ingredient stops being chopped when it is blended
        if ingredient.chopped:
            ingredient.chopped = False
        ingredient.triturated = True

    def __take_out(self, dish: Dish):
        '''This private method puts everything inside the blender into an empty dish
        :param dish: the empty dish of the chef'''
        if self.__preparation != None:
            dish.preparation = self.__preparation
        else:
            for ingredient in self.__ingredients:
                dish.fill(ingredient)
        # The blender is left empty
        self.reset()

    def __find_recipe(self) -> str|None:
        '''This private method will look for a recipe of the blender made with the ingredients inside.
        BLOCK 3: for now it always returns None, so no recipe is ever made.
        :return: the name of the recipe, or None if there is no recipe'''
        result = None
        # We look for a recipe of this equipment made exactly with the ingredients inside
        for recipe in self.__recipes:
            if recipe.matches(self.__ingredients, self.value):
                result = recipe.name
        return result

    def draw(self):
        '''This method draws the blender and the ingredients inside it'''
        super().draw()
        for ingredient in self.__ingredients:
            ingredient.draw(self.x, self.y)

    def reset(self):
        '''This is the method which will be invoked when a new game starts'''
        self.__ingredients = []
        self.__preparation = None