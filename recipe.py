from ingredients import Ingredient

class Recipe:
    """This is the class of the recipes of the game. A recipe is an exact set of
    ingredients (each one in a given state) plus the equipment it is made in."""

    def __init__(self, info:dict, data: dict):
        """
        This is the init method of the Recipe class.
        :param info: the dictionary of one recipe of "recipes_info" in the json
        :param data: the whole json, needed to create the Ingredient objects
        :param __name: the name of the recipe
        :param __image: the image of the recipe
        :param __ingredients: the ingredients the recepy needs and in what form (raw or chopped)
        :param __equipment: the equipment necesary to cook the recepy
        :param __points: the points the recepy gives given a success
        :param __time_limit: the ammount of time an order of a recepy can wait
        :param __penalty: the ammount of points substracted from the total when it's nor correctlh cooked
        """
        if not isinstance(info, dict) or not isinstance(data, dict):
            raise TypeError("The info of a recipe and the data must be dictionaries")
        self.__name = info["name"]
        self.__image = tuple(info["image"])
        # The ingredients the recipe needs, as Ingredient objects in the right state
        self.__ingredients = []
        for required in info["ingredients"]:
            ingredient = Ingredient(required["name"], data)
            ingredient.chopped = required["chopped"]
            self.__ingredients.append(ingredient)
        self.__equipment = info["equipment"]
        self.__points = info["points"]
        self.__time_limit = info["time_limit"]
        self.__penalty = info["penalty"]

    @property
    def name(self) -> str: return self.__name

    @property
    def image(self) -> tuple: return self.__image

    @property
    def ingredients(self) -> list: return list(self.__ingredients)

    @property
    def equipment(self) -> str: return self.__equipment

    @property
    def points(self) -> int: return self.__points

    @property
    def time_limit(self) -> int: return self.__time_limit

    @property
    def penalty(self) -> int: return self.__penalty

    def matches(self, ingredients: list, equipment: str) -> bool:
        """This method checks whether some ingredients in an equipment form this recipe and returns true if they match.
        The order does not matter, but nothing can be missing or extra.
        :param ingredients: the list of Ingredient objects inside the equipment
        :param equipment: the type of the equipment ("blender" or "pan")
        """
        # The equipment must be the right one and there must be exactly as many ingredients
        result = equipment == self.__equipment and len(ingredients) == len(self.__ingredients)
        # This list remembers which ingredients have been matched already,
        # so the same ingredient is never used twice
        used = []
        for i in range(len(ingredients)):
            used.append(False)
        # Every ingredient of the recipe has to be found among the ones that are not used yet
        for required in self.__ingredients:
            found = False
            for i in range(len(ingredients)):
                if not found and not used[i] and required == ingredients[i]:
                    used[i] = True
                    found = True
            if not found:
                result = False
        return result

    # def __same(self, required: dict, ingredient: Ingredient) -> bool:
    #     """This private method checks whether an ingredient is the one the recipe asks for.
    #     :param required: the dictionary of one ingredient of the recipe
    #     :param ingredient: the Ingredient object to check
    #     :return: True if it is the same ingredient in the same state"""
    #     # All the recipes use raw ingredients that have not been blended
    #     return (ingredient.name == required["name"] and ingredient.chopped == required["chopped"]
    #             and not ingredient.triturated and ingredient.raw)