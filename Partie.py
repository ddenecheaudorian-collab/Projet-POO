from Cartes import Monument, Etablissement
from Banque import Banque
from Joueur import Joueur
import numpy.random as npr
import random
from itertools import zip_longest

class De:
    def __init__(self):
        self._roll_mem:int = 0

    @property
    def roll_mem(self):
        return self._roll_mem
    @roll_mem.setter
    def roll_mem(self,nv):
        self._roll_mem = nv
    
    def roll(self):
        self._roll_mem = npr.randint(1,7)

class Partie:
    def __init__(self, verification = False):
        while True:
            try:
                temp = int(input("Avec combien de joueurs voulez-vous jouer ? [2,3,4]"))
                if not (2 <= temp <= 4):
                    print("Veuillez choisir un nombre de joueur entre 2 et 4")
                    continue
            except ValueError:
                print ("Veuillez saisir un nombre entier")
            else:
                break
        temp_liste = []
        for _ in range(temp):
            temp_liste.append(Joueur())
        self._liste_joueur = temp_liste
        self._banque:Banque = Banque(len(self._liste_joueur))
        self._De1:De = De()
        self._De2:De = De()
        self._modeIA:bool = bool(input(f"Jouer contre des IA ? [Y/N]").lower() == "y")
        self._verification:bool = verification
        self._historique:list[str] = []
        self._reserve_etablissement = {

            "Café": Etablissement("Café"),
            "Stade": Etablissement("Stade"),
            "Chaîne de télévision": Etablissement("Chaîne de télévision"),
            "Restaurant": Etablissement("Restaurant"),
            "Champs de Blé": Etablissement("Champs de Blé"),
            "Ferme": Etablissement("Ferme"),
            "Boulangerie": Etablissement("Boulangerie"),
            "Supérette": Etablissement("Supérette"),
            "Forêt": Etablissement("Forêt"),
            "Fromagerie": Etablissement("Fromagerie"),
            "Fabrique de meubles": Etablissement("Fabrique de meubles"),
            "Mine": Etablissement("Mine"),
            "Verger": Etablissement("Verger"),
            "Marché de Fruits et Légumes": Etablissement("Marché de Fruits et Légumes"),
            "Centre d'affaires": Etablissement("Centre d'affaires"),
            "Gare" : Monument("Gare"),
            "Centre Commercial" : Monument("Centre Commercial"),
            "Tour Radio" : Monument("Tour Radio"),
            "Parc d'attractions" : Monument("Parc d'attractions")

        }


        while True:
            try:
                
                test = int(input(f"Quel joueur commence la partie ? {list(range(1,len(self._liste_joueur)+1))}"))
                if 1 <= test <= len(self._liste_joueur):
                    self._joueur_actif:int = test-1
                else:
                    print("Veuillez choisir un joueur entre 1 et 4")
                    continue
                if self._modeIA:
                    test2 = int(input(f"Quel joueur voulez-vous controller ? {list(range(1,len(self._liste_joueur)+1))}"))
                    if 1 <= test2 <= len(self._liste_joueur):
                        for j in self._liste_joueur:
                            if j != self._liste_joueur[test2-1]:
                                j.est_IA = True
                        break
                    else:
                        print("Veuillez choisir un joueur entre 1 et 4")
                        continue
                break

            except ValueError:
                print ("Veuillez saisir un nombre entier")



    @property
    def liste_joueur(self):
        return self._liste_joueur
    @property
    def banque(self):
        return self._banque
    @property
    def De1(self):
        return self._De1
    @property
    def De2(self):
        return self._De2
    @property
    def modeIA(self):
        return self._modeIA
    @property
    def joueur_actif(self):
        return self._joueur_actif
    @joueur_actif.setter
    def joueur_actif(self, nv):
        self._joueur_actif = nv
    @property
    def historique(self):
        return self._historique
    @property
    def reserve_etablissement(self):
        return self._reserve_etablissement


    
    def est_finie(self): #Verifie si la partie est finie, donc si un joueur a construit ses 4 cartes monuments, renvoie True et le joueur qui a construit ses 4 monuments, sinon renvoie False,None
        for joueur in self._liste_joueur:
            temp = []
            for nom in joueur.liste_cartes:
                if joueur.liste_cartes[nom].type == "Monument":
                    temp.append(joueur.liste_cartes[nom])
            if all(monument._est_construit == True for monument in temp):
                return True, self._liste_joueur.index(joueur)+1
        return False,None

        

    def construire(self, joueur, nom_carte:str):
        carte_partie = self._reserve_etablissement[nom_carte] 

        if carte_partie.type == "Monument":
            if joueur.liste_cartes[nom_carte].est_construit:
                raise ValueError(f"Le joueur a déja construit le monument {nom_carte}")
            else:
                if self.banque.recevoir_argent(joueur,carte_partie.cout_construction):
                    joueur.construire(nom_carte)
                    return True

        if carte_partie.quantite == 0:
            raise ValueError(f"Il n'a plus de carte {nom_carte} dans la réserve")
        
        if carte_partie.type == "Complexe":
            if joueur.liste_cartes[nom_carte].quantite == 1:
                raise ValueError(f"Un joueur ne peut posséder qu'une seule carte {nom_carte}")
 
        if self.banque.recevoir_argent(joueur,carte_partie.cout_construction):
            joueur.construire(nom_carte)
            carte_partie.detruire()
            return True
        else:
            raise ValueError(f"Le joueur ne peut pas construire la carte {nom_carte}")

    def echange(self, joueur1): #joueur1 choisit la carte d'un autre joueur et ils font un echange

        listes_cartes = []

        for joueur in self._liste_joueur:
            temp = [
                joueur.liste_cartes[c]
                for c in joueur.liste_cartes
                if joueur.liste_cartes[c].type not in ["Complexe", "Monument"] and joueur.liste_cartes[c].quantite > 0
            ]
            listes_cartes.append(temp)

        # Affichage des cartes de tous les joueurs côte à côte
        print("==== CARTES DE CHAQUE JOUEUR ====")
        print()

        largeur = 35

        print("".join(
            f"{'Joueur ' + str(i+1):<{largeur}}"
            for i in range(len(self._liste_joueur))
        ))

        for ligne in zip_longest(*listes_cartes, fillvalue=None):
            print("".join(
                f"{carte.nom + ', Qté : ' + str(carte.quantite):<35}" if carte else f"{'':<35}"
                for carte in ligne
            ))

        print()

        if joueur1.est_IA: #Si le joueur qui initie l'echange est une IA (random) il choisit au hasard une de ses cartes, un joueur, et une carte de ce joueur, et ils echangent 

            indicej1 = self._liste_joueur.index(joueur1)
            carte1_aleatoire = joueur1.liste_cartes[random.choice(listes_cartes[indicej1]).nom]
            indicej2 = random.choice([i for i in range(len(self._liste_joueur)) if self._liste_joueur[i] is not joueur1])
            joueur2 = self._liste_joueur[indicej2]
            carte2_aleatoire = joueur2.liste_cartes[random.choice(listes_cartes[indicej2]).nom]

            carte1_aleatoire.detruire()
            carte2_aleatoire.detruire()
            
            joueur1.liste_cartes[carte2_aleatoire.nom].construire()
            joueur2.liste_cartes[carte1_aleatoire.nom].construire()

            print(f"Le joueur {indicej1+1} échange une carte {carte1_aleatoire.nom} avec une carte {carte2_aleatoire.nom} du joueur {indicej2+1}")
            print()

            return carte1_aleatoire, joueur2, carte2_aleatoire
            
        else: #Si le joueur n'est pas une IA on demande au joueur directement
            while True:
                try:
                    carte1 = joueur1.liste_cartes[input(f"\nChoisissez une carte du joueur {self._liste_joueur.index(joueur1)+1} que vous vous voulez échanger : ")]
                    joueur2 = self._liste_joueur[int(input(f"Choisissez le joueur avec lequel vous voulez échanger : {[i+1 for i in range(len(self._liste_joueur)) if self._liste_joueur[i] is not joueur1]}"))-1]
                    carte2 = joueur2.liste_cartes[input(f"\nChoisissez une carte du joueur {self._liste_joueur.index(joueur2)+1}: ")]

                    if carte1.type in ["Complexe","Monument"] or carte2.type in ["Complexe","Monument"]:
                        print(f"Impossible d'échanger les cartes {carte1.nom} et {carte2.nom}")
                        continue
                    if carte1.quantite == 0:
                        print(f"Le joueur {self._liste_joueur.index(joueur1)+1} ne possède pas la carte {carte1.nom}")
                        continue
                    if carte2.quantite == 0:
                        print(f"Le joueur {self._liste_joueur.index(joueur1)+1} ne possède pas la carte {carte1.nom}")
                        continue
                except:
                    continue
                else:
                    break
        
        carte1.detruire()
        carte2.detruire()

        joueur1.liste_cartes[carte2.nom].construire()
        joueur2.liste_cartes[carte1.nom].construire()

        print(f"Le joueur {self._liste_joueur.index(joueur1)+1} échange une carte {carte1.nom} avec une carte {carte2.nom} du joueur {self._liste_joueur.index(joueur2)+1}")
        print()

        return carte1, joueur2, carte2

    def nouvel_ordre_transaction(self, joueur_act:Joueur): # Reorganise la liste des joueurs pour effectuer les transactions dans le sens anti-horaire en partant du joueur actif
        joueurs = self._liste_joueur
        i = joueurs.index(joueur_act)

        return joueurs[i::-1] + joueurs[:i:-1]


    def jouer(self):
        fin_partie = False
        while not fin_partie: #Tant qu'un joueur n'a pas construit ses 4 monuments
            if self._joueur_actif >= len(self._liste_joueur): #Si le joueur qui a jouee le tour precedent etait le dernier joueur dans la liste, on recommence a partir du premier joueur
                self._joueur_actif = 0
            self.deroulement_partie()
            self._De1.roll_mem,self._De2.roll_mem = 0,0 #On reinitialise les lancer de de
            fin_partie, gagnant = self.est_finie() #On verifie si un joueur a construit ses 4 monuments

        print(f"==================================================== LE JOUEUR {gagnant} REMPORTE LA PARTIE ====================================================")

        listes_cartes = []
        
        for joueur in self._liste_joueur:
            temp = [
                joueur.liste_cartes[c]
                for c in joueur.liste_cartes
                if joueur.liste_cartes[c].type != "Monument" and joueur.liste_cartes[c].quantite > 0
            ] + [
                joueur.liste_cartes[c]
                for c in joueur.liste_cartes
                if joueur.liste_cartes[c].type == "Monument" and joueur.liste_cartes[c].est_construit == True
            ]
            listes_cartes.append(temp)

        # Affichage des cartes de tous les joueurs côte à côte
        print("======================================================== CARTES DE CHAQUE JOUEUR =======================================================")
        print()

        largeur = 40

        print("".join(
            f"{'Joueur ' + str(i+1):<{largeur}}"
            for i in range(len(self._liste_joueur))
        ))

        for ligne in zip_longest(*listes_cartes, fillvalue=None):
            print("".join(
                (
                    f"{carte.nom}, Qté : {carte.quantite}"
                    if carte.type != "Monument"
                    else f"{carte.nom}"
                )[:35].ljust(35) if carte else f"{'':<35}"
                for carte in ligne
            ))


        
            

    def deroulement_partie(self): #Methode principale
        print()
        print(f"================================================ TOUR DU JOUEUR {self._joueur_actif+1} ================================================")
        print()

        self._De1.roll()
        self._historique = []

        print("==== Argent de chaque joueur avant transactions (au format [Pièces de 1, Pièces de 5, Pièces de 10]) ====")
        print()
        for j in self._liste_joueur:
            print(f"Joueur {self._liste_joueur.index(j)+1} : [{j.argent[1]},{j.argent[5]},{j.argent[10]}] Total : {j.total_argent}")
        print()
        
        joueur = self._liste_joueur[self._joueur_actif]
        self._joueur_actif += 1
        for nom in joueur.liste_cartes: #On essaye d'abord de declencher les effets des monuments du joueur actif
            carte = joueur.liste_cartes[nom]
            if carte.type == "Monument":
                carte.effet_carte(joueur , self, self._De1, self._De2)

        roll = self._De1.roll_mem + self._De2.roll_mem

        print("==== LANCER DE DÉ ====")
        print()
        print(f"Dé 1 : {self._De1.roll_mem}")
        print(f"Dé 2 : {self._De2.roll_mem}")
        print()

        for nom in joueur.liste_cartes: #Puis on declenche les effets des etablissements
            carte = joueur.liste_cartes[nom]
            if carte.type != "Monument":
                carte.effet_carte(joueur , self, roll)
        if self._historique != []:
            print("==== Historique des effets de carte ====")
            print()
            print("\n".join(self._historique))
            print()
        
        print("==== Argent de chaque joueur apres transactions (au format [Pieces de 1, Pieces de 5, Pieces de 10]) ====")
        print()
        for j in self._liste_joueur:
            print(f"Joueur {self._liste_joueur.index(j)+1} : [{j.argent[1]},{j.argent[5]},{j.argent[10]}] Total : {j.total_argent}")
        print()

        if joueur.est_IA:
            if joueur.total_argent == 0:
                economiser = True
            else:
                economiser = True if npr.binomial(1,1/5) == 1 else False #L'IA random economise avec probabilite 1/5
        else:
            economiser = bool(input(f"Le joueur {self._liste_joueur.index(joueur)+1} doit-il économiser ? [Y/N]").lower() == "y")
            print()
        if economiser:
            print(f"Le joueur {self._liste_joueur.index(joueur)+1} économise")
            print()
            if joueur.est_IA:
                input()
        else:
            construction_possible = [] #On construit ici une liste qui contient tout les batiments que le joueur peut construire : Il en reste sur le plateau (partie) et le joueur a assez d'argent pour l'acheter
            for nom in self._reserve_etablissement:
                carte_temp = self._reserve_etablissement[nom]
                if carte_temp.type == "Monument":
                    if joueur.liste_cartes[nom].est_construit == False and joueur.total_argent >= joueur.liste_cartes[nom].cout_construction:
                        construction_possible.append(carte_temp)
                elif carte_temp.quantite > 0 and joueur.total_argent >= joueur.liste_cartes[nom].cout_construction:
                    construction_possible.append(carte_temp)
            for nom in joueur.liste_cartes:
                if joueur.liste_cartes[nom].type != "Monument":
                    if joueur.liste_cartes[nom].quantite > 0 and joueur.liste_cartes[nom].type == "Complexe":
                        for c in construction_possible:
                            if c.nom == nom:
                                construction_possible.remove(c)

            temp1 = [f"{c.nom}, Quantité disponible : {c.quantite}, Coût de Construction : {c.cout_construction}" for c in construction_possible if c.type != "Monument"] + [f"{c.nom}, Coût de Construction : {c.cout_construction}" for c in construction_possible if c.type == "Monument"]
            temp2 = [f"{joueur.liste_cartes[c].nom}, Quantité : {joueur.liste_cartes[c].quantite}" for c in joueur.liste_cartes if joueur.liste_cartes[c].type != "Monument" and joueur.liste_cartes[c].quantite > 0] + [f"{joueur.liste_cartes[c].nom}" for c in joueur.liste_cartes if joueur.liste_cartes[c].type == "Monument" and joueur.liste_cartes[c].est_construit == True]

            print(f"{'BATIMENTS CONSTRUCTIBLES':<85} BATIMENTS CONSTRUITS")

            for c1, c2 in zip_longest(temp1, temp2, fillvalue=""):
                print(f"{c1:<85} {c2}")
            print()

            if joueur.est_IA:
                temp3 = [c.nom for c in construction_possible if c.type != "Monument"] + [c.nom for c in construction_possible if c.type == "Monument"]
                carte_a_construire = random.choice(temp3)
            else:
                while True:
                    try:
                        test1 = False
                        carte_a_construire = input(f"Le joueur {self._liste_joueur.index(joueur)+1} possede un total de {joueur.total_argent} pieces, quelle carte voulez-vous construire ?")
                        for test in construction_possible:
                            if test.nom == carte_a_construire:
                                test1 = True
                        if test1:
                            break
                        else:
                            print("Veuillez choisir une carte que vous pouvez construire")

                    except:
                        continue
            if self._verification:
                print("==== Etat de la banque avant construction ====")
                print()
                print(f"{self.banque.reserve[1]} pieces de 1")
                print(f"{self.banque.reserve[5]} pieces de 5")
                print(f"{self.banque.reserve[10]} pieces de 10")
                print()
            self.construire(joueur,carte_a_construire)

            if joueur.est_IA:
                print(f"Le joueur {self._liste_joueur.index(joueur)+1} construit la carte {carte_a_construire}")

            if self._verification:
                print("==== Etat de la banque apres construction ====")
                print()
                print(f"{self.banque.reserve[1]} pieces de 1")
                print(f"{self.banque.reserve[5]} pieces de 5")
                print(f"{self.banque.reserve[10]} pieces de 10")
            
            if joueur.est_IA:
                input()


        
        

if __name__ == "__main__":
    P = Partie()
    P.jouer()
