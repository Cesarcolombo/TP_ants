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
        self.decay= 0.95

        # Liste de tous les indices des villes ex : 0, 1, 2, ..., n-1
        self.tous_indices = range(len(distances))

        # Variables pour stocker le meilleur chemin et la meilleure distance
        self.meilleur_chemin = None
        self.meilleure_distance = float('inf')
    



    def calculer_distance_chemin(self, chemin):
        dist=0
        for k in range(len(chemin)-1):
            dist+= self.distances[chemin[k]][chemin[k+1]]
        return dist
    

    def generer_tous_chemins(self):
        tous_chemins = []
        for k in range (self.n_fourmis):
            chemin=[rd.randint(0, len(self.distances) -1) ]
            while len(chemin) < len(self.distances):
                prochaines_probas = self.calculer_probabilites_mouvement(chemin)
                prochaine_ville = self.choisir_ville_suivante(prochaines_probas)
                chemin.append(prochaine_ville)
            tous_chemins.append(chemin, self.calculer_distance_chemin(chemin))
        return tous_chemins


    def calculer_probabilites_mouvement(self,chemin):
        probabilite = []
        prec= chemin[-1]
        for ville in range(len(self.distances)):
            if ville in chemin:
                probabilite.append(0)
            else:
                probabilite.append((self.pheromones[prec][ville])**self.alpha * (self.distances)**(-self.beta))
            if sum(probabilite) == 0 :
                return [0] * probabilite 
            else:
                return probabilite
    
    def choisir_ville_suivante(self,probabilite):
        return int(rd.choices(range(1,len(self.distances)) , probabilite))
    
    def deposer_pheromones(self, tous_chemins):
        chemins_trie = sorted(tous_chemins, key = lambda x: x[1])
        for chemin, distance in chemins_trie[:self.n_meilleurs ] :
            for i in range (len(chemin) -1):
                ville1, ville2= chemin[i] , chemin[i+1]
                self.pheromones[ville1][ville2] +=1.0/distance
        tous_chemins = chemins_trie
    
    def evaporer_pheromones(self):
        n = len(self.pheromones)
        for i in range(n):
            for j in range (n):
                self.pheromones[i][j] *= self.decay

    def run(self, callback_maj, evenement_arret):
        tous_chemins = self.generer_tous_chemins(self)
        for _ in range (self.n_iterations):
            tous_chemins = self.generer_tous_chemins(self) 
            self.deposer_pheromones(self)
            meilleur_chemin = tous_chemins[0]
            self.evaporer_pheromones(self)
            #appelle le callback
