#2-misol
class Car:
    def __init__(self, name, price):
        self.name = name
        self.__price = price

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        self.__price = new_price

#3-misol
class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.__battery = battery

    def get_battery(self):
        return self.__battery

    def set_battery(self, new_battery):
        self.__battery = new_battery
