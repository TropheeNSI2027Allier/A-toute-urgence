import time

class Game:
#traduire

    def __init__(self):
        self.__difficults = 0
        self.__time = 0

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
        return self.__time

    def reset_time(self):
        if self.__time != 0:
            self.__time = 0

    def run_time(self):
        self.reset_time()
        start = time.perf_counter()
        while self.__time != 0:
            self.__time = self.__time + 1
        end = time.perf_counter()


if __name__ == "__main__":
    import time

    start = time.time()
    total = sum(range(1, 1001))
    end = time.time()

    print(f"sum={total}")
    print(f"elapsed={end - start:.6f} seconds")