
class army():
    def __init__(self, id, first_name, last_name, gender, city, dicstanse):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.city = city
        self.distance = dicstanse

    def __str__(self):
        return f'{self.id},{self.first_name,},{self.last_name},{self.gender},{self.city},{self.distance}'


class Base:
    def __init__(self):
        self.building_1 = Building(1)
        self.building_2 = Building(2)


class Building:
    def __init__(self,number):
        self.number = number
        self.rooms = [Room(1),Room(2),Room(3),Room(4),Room(5),Room(6),Room(7),Room(8),Room(9),Room(10)]


class Room:
    def __init__(self ,number):
        self.number = number
        self.beds = [bed(1),bed(2),bed(3),bed(4),bed(5),bed(6),bed(7),bed(8)]
class bed:
    def __init__(self,number):
        self.number = number
        self.soldier = None