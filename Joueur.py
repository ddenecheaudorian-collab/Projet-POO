from Cartes import Monument, Etablissement
class Joueur:
    def __init__(self):
        self._est_IA:bool = False
        self._argent = {

            1 : 3,
            5 : 0,
            10 : 0

        }
        self._liste_cartes = {

            "Café": Etablissement("Café",True),
            "Stade": Etablissement("Stade",True),
            "Chaîne de télévision": Etablissement("Chaîne de télévision",True),
            "Restaurant": Etablissement("Restaurant",True),
            "Champs de Blé": Etablissement("Champs de Blé",True),
            "Ferme": Etablissement("Ferme",True),
            "Boulangerie": Etablissement("Boulangerie",True),
            "Supérette": Etablissement("Supérette",True),
            "Forêt": Etablissement("Forêt",True),
            "Fromagerie": Etablissement("Fromagerie",True),
            "Fabrique de meubles": Etablissement("Fabrique de meubles",True),
            "Mine": Etablissement("Mine",True),
            "Verger": Etablissement("Verger",True),
            "Marché de Fruits et Légumes": Etablissement("Marché de Fruits et Légumes",True),
            "Centre d'affaires": Etablissement("Centre d'affaires",True),
            "Gare" : Monument("Gare"),
            "Centre Commercial" : Monument("Centre Commercial"),
            "Tour Radio" : Monument("Tour Radio"),
            "Parc d'attractions" : Monument("Parc d'attractions")

        }
    @property
    def est_IA(self):
        return self._est_IA
    @est_IA.setter
    def est_IA(self,nv:bool):
        self._est_IA = nv
    @property
    def liste_cartes(self):
        return self._liste_cartes
    @property
    def argent(self):
        return self._argent
    @argent.setter
    def argent(self,nv):
        self._argent = nv
    @property
    def total_argent(self):
        s = 0
        for valeur in [1,5,10]:
            s += valeur*self._argent[valeur]
        return s

    def construire(self, nom_etablissement:str):
        carte = self._liste_cartes[nom_etablissement]
        carte.construire()


    def transfert(self, joueur2, montant, partie): #Faire JoueurA --> JoueurB revient a faire JoueurA --> Banque --> JoueurB, c'est ce qui est fait ici
        if self.total_argent <= montant:
            montant = self.total_argent
            
        if partie.banque.recevoir_argent(self, montant):
            partie.banque.donner_argent(joueur2, montant)
        else:
            return False
        return True

"""
joueur = Joueur()
cartes_elevage = []
for nom in joueur.liste_cartes:
    if joueur.liste_cartes[nom].type == "Naturel":
        cartes_elevage.append(joueur.liste_cartes[nom])
print(cartes_elevage)
print(cartes_elevage[0].nom)
print(cartes_elevage[1].nom)
"""