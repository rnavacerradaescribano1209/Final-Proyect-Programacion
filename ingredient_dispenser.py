from station import Station
from dish import Dish
from ingredients import Ingredient

class IngredientDispenser(Station):
    '''This is the subclass which stores the ingredient dispensers. It is a subclass of the mother class
    Station.'''

    def __init__(self, x:int, y:int,dictionary: dict, content:str):
        '''This is the init method of the ingredient dispensers subclass.
        :param x: the x coord of the ingredient dispensers
        :param y: the y coord of the ingredient dispensers
        :param dictionary: used to access the json constants
        :param content: the content (ingredient) which is dispensed'''
        super().__init__(content + '_box',x,y, dictionary)
        self.content = content

    @property
    def content(self)-> str:
        '''This is the property which returns the content parameter'''
        return self.__content

    @content.setter
    def content(self, value:str):
        '''This is the content setter, which will help us control the values that the content can take'''
        if not isinstance(value, str):
            raise TypeError("The content must be a str")
        elif value.lower() not in self.dictionary['conts']:
            raise ValueError(f"The content must be one of these: {list(self.dictionary['conts'])}")
        else:
            self.__content = value.lower()

    def chef_acts(self, dish: Dish|None) -> (Dish|None):
        '''This is the method which was inherited which will be invoked when we act on the ingredient dispensers.
        :param dish: the dish the chef is holding, or None if the chef is empty-handed
        :return: the corresponding ingredient in the dish if the chef presents a dish. Otherwise, it does nothing'''
        if not isinstance(dish, Dish|None):
            raise TypeError("The recipient for an ingredient must be a Dish")
        # A dirty dish must be washed before anything is put on it
        elif isinstance(dish, Dish) and not dish.dirty:
            dish.fill(Ingredient(self.content, self.dictionary))
        return dish