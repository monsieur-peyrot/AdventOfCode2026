# les deux modules suivants sont utilisés pour l'affichage des graphes
import matplotlib.pyplot as plt
import math
import heapq

class Graphe():
    """Graphe implémenté à l'aide d'un dictionnaire
    var = Graphe()      : crée un graphe vide
    var = Graphe(dict)  : crée un graphe à partir du dictionnaire 'dict'
    Les clefs du dictionnaires correspondent aux différents noeuds du graphe
    Les valeurs correspondent aux arêtes (noeud d'arrivée et poids)
    Exemple :
    {'A': [('M', 65), ('R', 90), ('T', 80)],
     'G': [('L', 70)],
     'L': [('G', 70), ('P', 230), ('T', 260)],
     'M': [('A', 65), ('P', 95), ('R', 90), ('T', 55)],
     'P': [('L', 230), ('M', 95), ('T', 130)],
     'R': [('A', 90), ('M', 90)],
     'T': [('A', 80), ('L', 260), ('M', 55), ('P', 130)]}
    """
    def __init__(self, noeuds = None):
        """Initialisation avec un graphe vide
        __noeuds est un dictionnaire
        - clé = Valeur du noeud (chaine, entier)
        - valeur = liste d'aretes (clé, poids)"""
        if noeuds is None:
            self.__noeuds = dict()
        else:
            self.__noeuds = noeuds

    def ajouter_noeud(self, noeud):
        """Ajoute un nouveau noeud au graphe"""
        if not noeud in self.__noeuds:
            self.__noeuds[noeud] = []

    def ajouter_arete(self, noeud1, noeud2, poids=1):
        """Ajoute une arête au graphe
        si poids n'est pas renseigné, il prendra la valeur 1
        si les noeuds n'existent pas encore, ils sont créés"""
        # On s'assure que les arètes existent
        self.ajouter_noeud(noeud1)
        self.ajouter_noeud(noeud2)
        # On crée la connexion noeud1 -> noeud2
        self.__noeuds[noeud1].append((noeud2, poids))

    def liste_noeuds(self):
        """Renvoie la liste des noeuds"""
        noeuds = list(self.__noeuds.keys())
        noeuds.sort()
        return noeuds

    def voisins(self, noeud):
        """Renvoie la liste des noeuds voisins de 'noeud'"""
        if noeud in self.__noeuds:
            return [i[0] for i in self.__noeuds[noeud]]
        else:
            return []

    def arete(self,noeud1, noeud2):
        """Renvoie le poids de l'arete noeud1->noeud2 ou 0 si pas d'arête"""
        if noeud2 not in self.voisins(noeud1):
            return 0
        for i in self.__noeuds[noeud1]:
            if i[0] == noeud2:
                return i[1]

    def parcours_en_largeur(self, noeud):
        """Parcours en largeur du graphe à partir du noeud précisé en argument"""
        if not(noeud in self.__noeuds.keys()):
            return None
        F = [noeud]
        resultat = []
        while len(F) != 0:
            S = F[0]
            for voisin in self.voisins(S):
                if not(voisin in resultat) and not(voisin in F):
                    F.append(voisin)
            resultat.append(F.pop(0))
        return resultat

    def parcours_en_profondeur(self, noeud):
        """Parcours en largeur du graphe à partir du noeud précisé en argument"""
        if not(noeud in self.__noeuds.keys()):
            return None
        P = [noeud]
        resultat = []
        while len(P) != 0:
            S = P.pop()
            resultat.append(S)
            for voisin in self.voisins(S):
                if not(voisin in resultat) and not(voisin in P):
                    P.append(voisin)
        return resultat

    def cherche_chemin(self, depart,arrivee):
        """Recherche d'un chemin dans un graphe depuis un sommet de départ vers un sommet d'arrivée"""
        if not(depart in self.__noeuds.keys()) or not(arrivee in self.__noeuds.keys()):
            return None
        pile = [(depart, [depart])]
        chemin = []
        while len(pile) != 0:
            noeud, chemin = pile.pop()
            liste_nouveaux_noeuds_voisins = [voisin for voisin in self.voisins(noeud) if not(voisin in chemin)]
            for voisin in liste_nouveaux_noeuds_voisins:
                if voisin == arrivee:
                    return chemin + [arrivee]
                pile.append((voisin, chemin + [voisin]))
        return None

    def cherche_tous_chemins(self, depart,arrivee):
        """Recherche tous les chemins dans un graphe depuis un sommet de départ vers un sommet d'arrivée"""
        chemins = []
        if not(depart in self.__noeuds.keys()) or not(arrivee in self.__noeuds.keys()):
            return None
        pile = [(depart, [depart])]
        chemin = []
        while len(pile) != 0:
            noeud, chemin = pile.pop()
            liste_nouveaux_noeuds_voisins = [voisin for voisin in self.voisins(noeud) if not(voisin in chemin)]
            for voisin in liste_nouveaux_noeuds_voisins:
                if voisin == arrivee:
                    chemins.append(chemin + [arrivee])
                pile.append((voisin, chemin + [voisin]))
        return chemins

    def longueur_chemin(self, chemin):
        """Donne la longueur (=somme des poids des arêtes rencontrées) d'un chemin donné en argument
        sous forme de liste. Si les poids sont tous égaux à 1, la longueur correspond au nombre
        d'arêtes rencontrées en parcourant le chemin."""
        longueur = 0
        premier_point = chemin[0]
        for i in range(1, len(chemin)):
            deuxieme_point = chemin[i]
            longueur = longueur + self.arete(premier_point, deuxieme_point)
            premier_point = deuxieme_point
        return longueur

    def cherche_chemin_optimal(self, depart, arrivee):
        """Recherche le chemin optimal (dans le sens plus petite distance) dans
        un graphe depuis un sommet de départ vers un sommet d'arrivée"""
        if not(depart in self.__noeuds.keys()) or not(arrivee in self.__noeuds.keys()):
            return None
        chemins = self.cherche_tous_chemins(depart, arrivee)
        chemin_optimal = chemins[0]
        for i in range(1, len(chemins)):
            if self.longueur_chemin(chemins[i]) < self.longueur_chemin(chemin_optimal):
                chemin_optimal = chemins[i]
        return chemin_optimal

    def cherche_cycles(self, noeud):
        """Recherche tous les cycles partant d'un certain sommet dans le graphe"""
        cycles = []
        for voisin in self.voisins(noeud):
            if voisin in self.voisins(noeud):
                chemins = self.cherche_tous_chemins(voisin, noeud)
                for chemin in chemins:
                    if len(chemin) > 2:
                        cycles.append([noeud] + chemin)
        return cycles

    def cherche_tous_cycles(self):
        """Recherche tous les cycles dans le graphe"""
        tous_cycles = []
        for noeud in self.__noeuds.keys():
            cycles = self.cherche_cycles(noeud)
            if cycles != []:
                tous_cycles.append(cycles)
        return tous_cycles

    def affiche(self):
        """Affiche une représentation du graphe avec les valeurs des poids"""
        x_noeuds = []
        y_noeuds = []
        angle = 0
        noeuds = self.liste_noeuds()
        N = len(noeuds)
        # on place d'abord tous les noeuds du graphe à égale distance sur un cercle unitaire
        for noeud in range(N):
            x_noeuds.append(math.cos(angle))
            y_noeuds.append(math.sin(angle))
            angle += 2 * math.pi / N
        plt.scatter(x_noeuds, y_noeuds,  marker = "o")
        # on écrit ensuite les étiquettes des différents noeuds
        for noeud in range(N):
            plt.annotate(noeuds[noeud], xy = (x_noeuds[noeud], y_noeuds[noeud]), size = 'xx-large')
        # pour chaque noeud du graphe...
        for i in range(N):
            x0 = x_noeuds[i]
            y0 = y_noeuds[i]
            noeud = noeuds[i]
            # ... on regarde quels sont les noeuds voisins
            voisins = self.voisins(noeud)
            # pour chaque voisin...
            for j in voisins:
                x1 = 0
                y1 = 0
                for k in range(N):
                    if j == noeuds[k]:
                        x1 = x_noeuds[k]
                        y1 = y_noeuds[k]
                        break
                # on trace un vecteur entre le noeud de départ et le voisin considéré
                plt.arrow(x0, y0, x1 - x0, y1 - y0, length_includes_head=True, head_width = 0.05, head_length = 0.1)
                # et on affiche le poids au milieu du vecteur
                poids = self.arete(noeud, noeuds[k])
                plt.annotate(str(poids), xy = ((x0 + x1) / 2, (y0 + y1) / 2),  size = 'large', color = 'red')
        # on affiche la représentation graphique obtenue
        plt.show()
        
    def dijkstra(self, depart, arrivee):
        """Plus court chemin de 'depart' à 'arrivee' (somme des poids minimale)
        par l'algorithme de Dijkstra. Renvoie la liste des noeuds du chemin,
        ou None s'il n'existe pas de chemin. Les poids doivent être positifs."""
        if depart not in self.__noeuds or arrivee not in self.__noeuds:
            return None
        distances = {depart: 0}      # meilleure distance connue depuis 'depart'
        precedent = {}               # pour reconstruire le chemin
        a_traiter = [(0, depart)]    # tas de couples (distance, noeud)
        deja_traites = set()
        while a_traiter:
            distance, noeud = heapq.heappop(a_traiter)
            if noeud in deja_traites:
                continue             # entrée périmée, une meilleure distance a déjà été traitée
            if noeud == arrivee:
                break                # sa distance est définitive
            deja_traites.add(noeud)
            for voisin, poids in self.__noeuds.get(noeud, []):
                nouvelle = distance + poids
                if voisin not in distances or nouvelle < distances[voisin]:
                    distances[voisin] = nouvelle
                    precedent[voisin] = noeud
                    heapq.heappush(a_traiter, (nouvelle, voisin))
        if arrivee not in distances:
            return None
        # Reconstruction du chemin en remontant les prédécesseurs
        chemin = [arrivee]
        while chemin[-1] != depart:
            chemin.append(precedent[chemin[-1]])
        chemin.reverse()
        return chemin
    
    def distances_depuis(self, depart):
        """Parcours en largeur depuis 'depart'. Renvoie un dictionnaire
        {noeud: distance} où la distance est le nombre minimal d'arêtes
        depuis 'depart', pour tous les noeuds atteignables.
        Renvoie None si 'depart' n'est pas un noeud du graphe."""
        if depart not in self.__noeuds:
            return None
        distances = {depart: 0}
        file = [depart]
        i = 0                      # indice du prochain noeud à traiter dans la file
        while i < len(file):
            noeud = file[i]
            i += 1
            for voisin in self.voisins(noeud):
                if voisin not in distances:      # jamais rencontré
                    distances[voisin] = distances[noeud] + 1
                    file.append(voisin)
        return distances