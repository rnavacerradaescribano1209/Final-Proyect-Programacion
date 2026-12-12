import pyxel
from ingredients import Ingredient

# Creating the dish class
class Dish:
    '''This is the class which contains the dishes'''
    def __init__(self, dictionary:dict):
        '''This is the init method of the Dish class.
        :param dictionary: used to access the json constants'''
        self.__dict = dictionary
        # self.x = x
        # self.y = y
        self.__ingredients = []
        self.dirty = False
        # A new dish has no preparation
        self.__preparation = None

    # @property
    # def x(self) -> int:
    #     '''This returns the x coordinate of the dish'''
    #     return self.__x

    # @property
    # def y(self) -> int:
    #     '''This returns the y coordinate of the dish'''
    #     return self.__y

    @property
    def image(self)-> tuple:
        '''This returns the corresponding dish's images depending on whether it is
        dirty or not'''
        if self.dirty:
            result = tuple(self.__dict["dirty_dish_image"])
        else:
            result = tuple(self.__dict["clean_dish_image"])
        return result

    @property
    def ingredients(self) -> list:
        '''This returns what the dish contains'''
        return list(self.__ingredients) 

    @property
    def dirty(self)-> bool:
        '''This returns whether the dish is dirty or not'''
        return self.__dirty

    @property
    def preparation(self) -> (str|None):
        '''This returns the preparation the dish contains, or None if there is no preparation'''
        return self.__preparation

    @property
    def is_empty(self) -> bool:
        '''This returns whether the dish is empty or not'''
        if len(self.__ingredients) == 0 and self.__preparation is None:
            result = True
        else:
            result = False
        return result

    # @x.setter
    # def x(self, value:int):
    #     '''We use this setter to control the values of x'''
    #     if not isinstance(value,int):
    #         raise TypeError("The x coord must be an int.")
    #     elif value<0 or (value+self.__dict['squares']['width'])>self.__dict['squares']["board_width"]:
    #         raise ValueError("The x coordinate must be within the board limits.")
    #     else:
    #         self.__x = value

    # @y.setter
    # def y(self, value:int):
    #     '''We use this setter to control the values of y'''
    #     if not isinstance(value,int):
    #         raise TypeError("The y coord must be an int.")
    #     elif value<self.__dict['squares']['service_board_height'] or (value+self.__dict['squares']['height'])>self.__dict['squares']["board_height"]:
    #         # The height cannot be smaller than 32 pyxels since that's what the service board takes up
    #         raise ValueError("The y coordinate must be within the board limits.")
    #     else:
    #         self.__y = value

    @preparation.setter
    def preparation(self,value:str|None):
        '''This setter is used to control the values of the preparation'''
        if value is None:
            self.__preparation = value
        elif not isinstance(value,str):
            raise TypeError('The preparation must be a str or None')
        elif self.__find_recipe(value) is None:
            raise ValueError(f"{value} is not a valid recipe")
        else:
            self.__preparation = value
        

    @ingredients.setter
    def ingredients(self, value:list):
        '''This setter is used to control the values of 'ingredients'.'''
        if not isinstance(value, list):
            raise TypeError("Ingredients must be a list")
        for element in value:
            if not isinstance(element, Ingredient):
                raise TypeError("The elements of ingredients must be Ingredient.")
        self.__ingredients = value

    @dirty.setter
    def dirty(self, value:bool):
        '''This setter is used to control the values of 'dirty'.'''
        if not isinstance(value, bool):
            raise TypeError("Dirty must be a boolean")
        else:
            self.__dirty = value

    def fill(self, ingredient: Ingredient):
        '''This method fills the plate with the corresponding ingredient
        :param ingredient: the ingredient which is added to the dish'''
        if not isinstance(ingredient, Ingredient):
            raise TypeError("What we add to the dish must be an Ingredient")
        else:
            self.__ingredients.append(ingredient)

    def empty(self):
        '''This method turns a full dish into an empty one (empties the ingredients list).
        Also deletes the preparation'''
        self.__ingredients = []
        self.__preparation = None

    def __find_recipe(self, name:str) -> dict|None:
        '''This private auxiliary method looks for the recipe in the json
        :param name: the name of the recipe
        :return: the dict with the info or the recipe, or None if it's no recipe'''
        result = None
        # We go through the json looking for the recipe name
        for recipe in self.__dict["recipes_info"]:
            if recipe["name"] == name:
                result = recipe
        return result


    def draw(self, x:int, y:int):
        '''This is the draw method which draws the dish in the corresponding coords
        :param x: the x coord of the dish drawing.
        :param y: the y coord of the dish drawing.'''
        # First, we draw the dish
        bank, u, v, width, height = self.image
        pyxel.blt(x,y,bank,u,v,width,height,self.__dict["transparent_color"]) 

        # Now we draw the preparation, if there is one.
        if self.__preparation is not None:
            recipe_image = self.__find_recipe(self.preparation)["image"]
            bank, u, v, width, height = recipe_image
            pyxel.blt(x,y,bank,u,v,width,height,self.__dict["transparent_color"]) 
        # If there is no completed preparation we draw the ingredient on the dish.
        else:
            for ingredient in self.__ingredients:
                ingredient.draw(x,y)