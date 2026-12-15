import time

class Game:
#traduire

    def __init__(self):
        self.__difficults = 0
        self.__time = 0
        self.__start = 0

    '''
    Il y a que 3 difficultés :
    1 Facile
    2 Moyen
    3 Difficile
    Si difficulté 0, sa veut dire qu'il est null
    '''

    def set_difficulty(self, number):
        assert 0 == number or 3 >= number, "This difficulty is not existing"
        self.__difficults = number

    def get_difficulty(self):
        return self.__difficults

    def reset_difficulty(self):
        self.__difficults = 0

    def get_time(self):
        self.__time = time.monotonic() - self.start
        return self.__time

    def reset_time(self):
        if self.__time != 0:
            self.__time = 0

    def run_time(self):
        self.__start = time.monotonic()


if __name__ == "__main__":
    uwu = "Luka"
