import random as r
class Ticket:

    def __init__ (self,number:int,start_time:int,data:dict):
        """
        The Ticket class will create the tickets displayed on the service board
        Each ticket will get a dish randomly assigned and a starting time
        :param number: The position in which the ticket will appear.
            If it's 1, it will appear the first in the first slot. If 4, it will wait until there's one slot available and appear in that slot
        :param __data: Reads the dictionary containing all the constants
        :param dish: The name of the dish the order has been assigned
        :param base: The base sprite of the ticket an the position it's in
        :param active: Tells if the ticket is in display or if it's waiting so you can't hand out dishes clients haven't ordered yet and get points 
        :param starting_time: The time at which the ticket becomes active. It's used to track how much time did you take on serving it and give points accordingly
        """

        self.number = number
        self.__data = data
        self.dish = self.__data[r.randint(0,2)]
        self.base = tuple(*self.__data.get("position")[self.number],*self.__data.get("base")) #🍐 hacer que no vaya por numero sino por slot avierto
        self.start_time = start_time
        self.active = False


    @property
    def number (self) -> int: return self.__number

    @number.setter
    def number (self,number:int):
        if not isinstance(number,int):
            raise TypeError("The value for number is not a number")
        elif number<0:
            raise ValueError("The value for number cannot be negative")
        else:
            self.__number=number