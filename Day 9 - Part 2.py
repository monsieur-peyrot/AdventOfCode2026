import sys

sys.setrecursionlimit(100000)

# Directions : 0 = haut, 1 = droite, 2 = bas, 3 = gauche
DX = [0, 1, 0, -1]
DY = [-1, 0, 1, 0]

# Pour chaque forme, les directions vers lesquelles elle est reliée
FORMES = {"|": [0, 2], "-": [1, 3], "F": [1, 2], "7": [2, 3], "L": [0, 1], "J": [0, 3]}
COUTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


class Etat:

    def __init__(self, libre):
        # libre[y][x] vaut True si la case n'est pas un obstacle
        self.libre = libre
        self.N = len(libre)
        self.nb_cases = 0
        self.nb_liens = 0
        self.liens = []
        self.bout = {}
        self.a_verifier = []
        self.journal = []
        for y in range(self.N):
            ligne = []
            for x in range(self.N):
                ligne.append([-1, -1, -1, -1])
                if libre[y][x]:
                    self.nb_cases += 1
                    self.bout[(x, y)] = (x, y)
                    self.a_verifier.append((x, y))
            self.liens.append(ligne)
        for y in range(self.N):
            for x in range(self.N):
                for d in range(4):
                    if not libre[y][x] or not self.est_libre(x + DX[d], y + DY[d]):
                        self.liens[y][x][d] = 0

    def est_libre(self, x, y):
        if x < 0 or x >= self.N or y < 0 or y >= self.N:
            return False
        return self.libre[y][x]

    # --- Modifications (toutes notées dans le journal pour pouvoir revenir en arrière) ---

    def ecrire_lien(self, x, y, d, valeur):
        self.journal.append(("lien", x, y, d, self.liens[y][x][d]))
        self.liens[y][x][d] = valeur

    def ecrire_bout(self, case, valeur):
        # valeur = None pour retirer la case du dictionnaire
        self.journal.append(("bout", case, self.bout.get(case)))
        if valeur is None:
            del self.bout[case]
        else:
            self.bout[case] = valeur

    def ecrire_nb_liens(self, valeur):
        self.journal.append(("nb", self.nb_liens))
        self.nb_liens = valeur

    def annuler(self, marque):
        # On défait tout ce qui a été fait depuis la marque
        while len(self.journal) > marque:
            entree = self.journal.pop()
            if entree[0] == "lien":
                self.liens[entree[2]][entree[1]][entree[3]] = entree[4]
            elif entree[0] == "bout":
                if entree[2] is None:
                    del self.bout[entree[1]]
                else:
                    self.bout[entree[1]] = entree[2]
            else:
                self.nb_liens = entree[1]
        self.a_verifier = []

    # --- Raisonnement ---

    def compter(self, x, y):
        oui = 0
        inconnu = 0
        for d in range(4):
            if self.liens[y][x][d] == 1:
                oui += 1
            elif self.liens[y][x][d] == -1:
                inconnu += 1
        return oui, inconnu

    def interdire(self, x, y, d):
        if self.liens[y][x][d] == 1:
            return False
        if self.liens[y][x][d] == -1:
            x2 = x + DX[d]
            y2 = y + DY[d]
            self.ecrire_lien(x, y, d, 0)
            self.ecrire_lien(x2, y2, (d + 2) % 4, 0)
            self.a_verifier.append((x, y))
            self.a_verifier.append((x2, y2))
        return True

    def relier(self, x, y, d):
        if self.liens[y][x][d] == 0:
            return False
        if self.liens[y][x][d] == 1:
            return True
        x2 = x + DX[d]
        y2 = y + DY[d]
        a = (x, y)
        b = (x2, y2)
        oui_a, inconnu_a = self.compter(x, y)
        oui_b, inconnu_b = self.compter(x2, y2)
        if oui_a >= 2 or oui_b >= 2:
            return False
        bout_a = self.bout[a]
        bout_b = self.bout[b]
        self.ecrire_lien(x, y, d, 1)
        self.ecrire_lien(x2, y2, (d + 2) % 4, 1)
        self.ecrire_nb_liens(self.nb_liens + 1)
        self.a_verifier.append(a)
        self.a_verifier.append(b)
        if bout_a == b:
            # On ferme une boucle : c'est bon seulement si elle passe partout
            return self.nb_liens == self.nb_cases
        self.ecrire_bout(bout_a, bout_b)
        self.ecrire_bout(bout_b, bout_a)
        if oui_a == 1:
            self.ecrire_bout(a, None)
        if oui_b == 1:
            self.ecrire_bout(b, None)
        # Les deux bouts de la nouvelle chaîne ne doivent pas se relier tout de suite
        if self.nb_liens + 1 < self.nb_cases:
            for dd in range(4):
                if (bout_a[0] + DX[dd], bout_a[1] + DY[dd]) == bout_b:
                    if self.liens[bout_a[1]][bout_a[0]][dd] == -1:
                        if not self.interdire(bout_a[0], bout_a[1], dd):
                            return False
        return True

    def propager(self):
        while len(self.a_verifier) > 0:
            x, y = self.a_verifier.pop()
            oui, inconnu = self.compter(x, y)
            if oui + inconnu < 2:
                return False
            if oui == 2:
                for d in range(4):
                    if self.liens[y][x][d] == -1:
                        if not self.interdire(x, y, d):
                            return False
            elif oui + inconnu == 2:
                for d in range(4):
                    if self.liens[y][x][d] == -1:
                        if not self.relier(x, y, d):
                            return False
        return True

    def chercher_inconnu(self, depart):
        # Cherche un lien inconnu à partir de la case numéro "depart" (numérotée ligne par ligne)
        for numero in range(depart, self.N * self.N):
            y = numero // self.N
            x = numero % self.N
            for d in range(4):
                if self.liens[y][x][d] == -1:
                    return numero, d
        return None, None


def resoudre(etat, depart):
    if not etat.propager():
        return False
    numero, d = etat.chercher_inconnu(depart)
    if numero is None:
        return True
    x = numero % etat.N
    y = numero // etat.N
    # Premier essai : on relie
    marque = len(etat.journal)
    if etat.relier(x, y, d):
        if resoudre(etat, numero):
            return True
    etat.annuler(marque)
    # Deuxième essai : on interdit
    if etat.interdire(x, y, d):
        if resoudre(etat, numero):
            return True
    return False


def calculer(grid):
    N = len(grid)
    libre = []
    for y in range(N):
        ligne = []
        for x in range(N):
            ligne.append(grid[y][x] != "#")
        libre.append(ligne)
    etat = Etat(libre)
    # On donne au programme les traces déjà connues
    for y in range(N):
        for x in range(N):
            if grid[y][x] in FORMES:
                for d in range(4):
                    if d in FORMES[grid[y][x]]:
                        if not etat.relier(x, y, d):
                            return None
                    else:
                        if not etat.interdire(x, y, d):
                            return None
    if not resoudre(etat, 0):
        return None
    # On retrouve la lettre de chaque case et on calcule le temps d'impression
    total = 0
    lignes = []
    for y in range(N):
        ligne = ""
        for x in range(N):
            if not libre[y][x]:
                ligne += "#"
                continue
            dirs = []
            for d in range(4):
                if etat.liens[y][x][d] == 1:
                    dirs.append(d)
            for forme in FORMES:
                if FORMES[forme] == dirs:
                    ligne += forme
                    total += COUTS[forme] * (1 + y + 1000 * x)
        lignes.append(ligne)
    return total, lignes


# Ouverture du fichier "puzzle input"

with open('input.txt', 'r', encoding="utf-8") as file:
    lignes = file.readlines()

grid = []
for ligne in lignes:
    grid.append(ligne.strip())

#grid = ["F-7#F7", "L.....", "F..JF.", "L..7..", "F.....", "L-J#LJ"]

resultat = calculer(grid)
print(resultat[0])