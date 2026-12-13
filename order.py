import pyxel
from recipe import Recipe

class Order:
    '''This is the class of the orders of the customers. Each order asks for one recipe
    and has a time counter: when it reaches 0 the order is lost.'''

    def __init__(self, recipe: Recipe, data: dict):
        '''This is the init method of the Order class.
        :param recipe: the recipe the customer asks for
        :param data: the dict used to access the constants in the json'''
        if not isinstance(recipe, Recipe):
            raise TypeError("The recipe of an order must be a Recipe")
        self.__recipe = recipe
        self.__data = data
        # The time left is counted in frames, like the timer of the service
        self.__frames_left = recipe.time_limit * data["game"]["fps"]

    @property
    def recipe_name(self) -> str:
        '''This returns the name of the recipe the customer asks for'''
        return self.__recipe.name

    @property
    def points(self) -> int:
        '''This returns the points scored when the order is delivered'''
        return self.__recipe.points

    @property
    def penalty(self) -> int:
        '''This returns the points lost when the order runs out of time'''
        return self.__recipe.penalty

    @property
    def time_left(self) -> int:
        '''This returns the seconds left, rounded up so the counter shows 0 only when it is over'''
        fps = self.__data["game"]["fps"]
        return (self.__frames_left + fps - 1) // fps

    @property
    def is_expired(self) -> bool:
        '''This returns whether the time of the order has run out'''
        return self.__frames_left == 0

    def update(self):
        '''This method is called in every frame and makes the time counter go down'''
        if self.__frames_left > 0:
            self.__frames_left -= 1

    def draw(self, x: int, y: int):
        '''This method draws the ticket of the order: the base, the icon of the finished
        dish, the ingredients it needs and its time counter.
        :param x: the x coord of the ticket
        :param y: the y coord of the ticket'''
        ticket = self.__data["ticket"]
        colkey = self.__data["transparent_color"]
        # The base of the ticket and the icon of the finished dish
        pyxel.blt(x, y, *ticket["base"], colkey)
        icon_x, icon_y = ticket["icon_offset"]
        pyxel.blt(x + icon_x, y + icon_y, *self.__recipe.image, colkey)
        # The ingredients, with their small ticket sprites, each one in its own slot
        # (3 slots, because no recipe has more than 3 ingredients)
        slots = ticket["ingredient_slots"]
        ingredients = self.__recipe.ingredients
        for i in range(len(ingredients)):
            # If a recipe had more ingredients than slots, the extra ones are not drawn
            if i < len(slots):
                slot_x, slot_y = slots[i]
                image = ticket["ingredient_images"][ingredients[i].name]
                pyxel.blt(x + slot_x, y + slot_y, *image, colkey)
        # The time counter
        text_x, text_y = ticket["counter_offset"]
        pyxel.text(x + text_x, y + text_y, str(self.time_left), ticket["counter_colour"])