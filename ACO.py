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
            tous_chemins.append((chemin, self.calculer_distance_chemin(chemin)))
        return tous_chemins


    def calculer_probabilites_mouvement(self,chemin):
        probabilite = []
        prec= chemin[-1]
        for ville in range(len(self.distances)):
            if ville in chemin:
                probabilite.append(0)
            else:
                probabilite.append((self.pheromones[prec][ville])**self.alpha * (self.distances[prec][ville])**(-self.beta))
        if sum(probabilite) == 0 :
            return [0] * len(probabilite)
        else:
            total= sum(probabilite)
            return [p/ total for p in probabilite]
    
    def choisir_ville_suivante(self,probabilite):
        return rd.choices(self.tous_indices , probabilite)[0]
    
    def deposer_pheromones(self, tous_chemins: list):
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
        for iteration in range (self.n_iterations):
            # Vérifier si l'arrêt a été demandé
            if evenement_arret.is_set():
                break

            tous_chemins = self.generer_tous_chemins() 
            self.deposer_pheromones(tous_chemins)
            meilleur_chemin = tous_chemins[0]
            self.meilleure_distance= min(meilleur_chemin[1], self.meilleure_distance)
            self.evaporer_pheromones()
            #appelle le callback
            callback_maj(iteration, meilleur_chemin[0], self.pheromones)
            
            # Petite pause pour permettre la mise à jour de l'interface
            time.sleep(0.1)



if __name__ == "__main__":
    distances = [
        [0, 2, 9, 10],
        [1, 0, 6, 4],
        [15, 7, 0, 8],
        [6, 3, 12, 0]
    ]
    # Créer une instance de la colonie de fourmis
    colonie_fourmis = AntColony(distances, n_fourmis=3, n_meilleurs=5, n_iterations=100, decroissance=0.95, alpha=1, beta=2)
    
    def callback_maj(iteration, meilleur_chemin, pheromones):
        """
        Fonction de callback appeler après chaque itération.

        Paramètres
        ----------
        iteration : int
            L'itération actuelle.
        meilleur_chemin : tuple
            Le meilleur chemin trouvé jusqu'à présent.
        pheromones : list
            La matrice des phéromones.

        Retourne
        -------
        None
        """
        if iteration % 10 == 0:
            print(f"Itération {iteration}: Meilleur chemin {meilleur_chemin} avec distance {colonie_fourmis.meilleure_distance}")
            print("Matrice des phéromones:")
            for ligne in pheromones:
                print(ligne)

    # Créer un événement d'arrêt
    evenement_arret = threading.Event()
    # Exécuter l'algorithme dans le thread principal pour cet exemple
    colonie_fourmis.run(callback_maj, evenement_arret)
    # Meillere chemin trouvé
    print(f"Meilleur chemin trouvé : {colonie_fourmis.meilleur_chemin} avec une distance de {colonie_fourmis.meilleure_distance}")