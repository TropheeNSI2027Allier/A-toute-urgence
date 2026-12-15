import random

SOMMETS = ["Hopital", "Caserne", "Mairie", "Ecole", "Gare", "Parc", "Stade", "Marche",
           "Usine", "Pharmacie", "Piscine", "Cinema", "Lycee", "Musee", "Port"]

TAILLES = {1: 6, 2: 10, 3: 15}


class Graphe:

    def __init__(self):
        self.__plan = {}

    @property
    def plan(self):
        return self.__plan

    def __len__(self):
        return len(self.__plan)

    def ajouter_lieu(self, lieu):
        if lieu not in self.__plan:
            self.__plan[lieu] = []

    def ajouter_route(self, a, b):
        assert a in self.__plan, "salle inconnue : " + str(a)
        assert b in self.__plan, "salle inconnue : " + str(b)
        if b not in self.__plan[a]:
            self.__plan[a].append(b)
            self.__plan[b].append(a)

    def lieux(self):
        return list(self.__plan)

    def voisins(self, lieu):
        assert lieu in self.__plan, "lieu inconnue : " + str(lieu)
        return sorted(self.__plan[lieu])

    def sont_voisines(self, a, b):
        assert a in self.__plan, "lieu inconnue : " + str(a)
        assert b in self.__plan, "lieu inconnue : " + str(b)
        return b in self.__plan[a]

    def degre(self, lieu):
        assert lieu in self.__plan, "lieu inconnue : " + str(lieu)
        return len(self.__plan[lieu])

    def nb_routes(self):
        total = 0
        for salle in self.__plan:
            total = total + len(self.__plan[salle])
        return total // 2


def construire_graphe(difficulte):
    # à constuire
    pass


if __name__ == "__main__":
    print("graphe ok")
