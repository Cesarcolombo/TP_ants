import random as rd
import time
import threading

class AntColony:
    def __init__(self, distances : list, n_fourmis : int, n_meilleurs : int, n_iterations : int, decroissance : float, alpha : float = 1, beta : float = 2):
        self.distances= distances
        self.pheromones= [[1.0 for _ in range(len(distances))]for _ in range (len(distances))]
        self.n_fourmis = n_fourmis
        self.n_meilleurs = n_meilleurs
        self.n_iterations = n_iterations
        self.decroissance = decroissance
        self.alpha = alpha
        self.beta = beta

        # Liste de tous les indices des villes ex : 0, 1, 2, ..., n-1
        self.tous_indices = range(len(distances))

        # Variables pour stocker le meilleur chemin et la meilleure distance
        self.meilleur_chemin = None
        self.meilleure_distance = float('inf')
    

    def run(self, callback_maj, evenement_arret):
        pass

    def calculer_distance_chemin(self, chemin):
        dist=0
        for k in range(len(chemin)-1):
            dist+= self.distances[chemin[k]][chemin[k+1]]
        return dist
    

    def generer_tous_chemins(self):
        depart= rd.randint(0,len(self.distances) - 1)
        pass

    def calculer_probabilites_mouvement(self,chemin):
        probabilite = []
        prec= chemin[-1]
        for ville in range(len(self.distances)):
            if ville in chemin:
                probabilite.append(0)
            else:
                probabilite.append((self.pheromones[prec][ville])**self.alpha * (self.distances)**(-self.beta))
            return probabilite
    
    def choisir_ville_suivante(self,probabilite):

    