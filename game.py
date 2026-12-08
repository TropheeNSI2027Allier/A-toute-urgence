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
    def chrono(duree):
        """
        Chronomètre qui affiche l'avancement en secondes.
        :param duree: Durée totale en secondes (int)
        """
        if not isinstance(duree, int) or duree <= 0:
            raise ValueError("La durée doit être un entier positif.")

        print(f"Chronomètre démarré pour {duree} secondes...")
        start_time = time.time()

        try:
            for sec in range(1, duree + 1):
                time.sleep(1)  # Attendre 1 seconde
                elapsed = int(time.time() - start_time)
                print(f"⏱ Temps écoulé : {elapsed} s / {duree} s")
            print("✅ Chronomètre terminé.")
        except KeyboardInterrupt:
            print("\n⏹ Chronomètre interrompu par l'utilisateur.")


    # Exemple d'utilisation
    if __name__ == "__main__":
        try:
            duree_input = input("Entrez la durée en secondes : ")
            duree = int(duree_input)
            chrono(duree)
        except ValueError:
            print("Erreur : veuillez entrer un entier positif.")


