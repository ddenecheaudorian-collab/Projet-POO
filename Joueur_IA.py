import random

from Banque import trouver_paiement
from Joueur import Joueur


class Joueur_IA(Joueur):
    """
    Joueur controlé par l'ordinateur.

    Il possède exactement les mêmes pièces, cartes, méthodes (construire, transfert, ...)
    que Joueur. La seule différence : chaque fois que le jeu demande une décision
    (construire ou économiser, relancer les dés, choisir une cible, échanger des cartes),
    il répond au hasard, mais toujours parmi des choix légaux.
    """

    est_ia = True

    def __init__(self):
        super().__init__()

    # ------------------------------------------------------------------ utilitaires
    def _autres_joueurs(self, partie):
        return [j for j in partie.liste_joueur if j is not self]

    # ------------------------------------------------------------------ construction
    def constructions_possibles(self, partie):
        """
        Renvoie la liste des noms de cartes que l'IA peut réellement construire :
        - monument pas encore construit
        - établissement encore disponible dans la réserve
        - un seul exemplaire pour les cartes de type "Complexe"
        - l'IA a assez d'argent ET la banque est capable de faire la monnaie
        """
        possibles = []
        for nom, carte_reserve in partie.reserve_etablissement.items():
            carte_joueur = self._liste_cartes[nom]

            if carte_reserve.type == "Monument":
                if carte_joueur.est_construit:
                    continue
            else:
                if carte_reserve.quantite <= 0:
                    continue
                if carte_reserve.type == "Complexe" and carte_joueur.quantite > 0:
                    continue

            paiement = trouver_paiement(carte_reserve.cout_construction, self._argent, partie.banque.reserve)
            if paiement is not None:
                possibles.append(nom)
        return possibles

    def choisir_construction(self, partie):
        """
        Choisit au hasard entre chaque construction possible et "économiser".
        Renvoie le nom de la carte à construire, ou None si l'IA économise
        (c'est aussi le cas quand elle ne peut rien construire).
        """
        options = self.constructions_possibles(partie) + [None]
        return random.choice(options)

    # ------------------------------------------------------------------ dés
    def veut_lancer_deuxieme_de(self):
        """Gare : lancer un deuxième dé ?"""
        return random.choice([True, False])

    def veut_relancer_des(self):
        """Tour Radio : relancer les dés ?"""
        return random.choice([True, False])

    # ------------------------------------------------------------------ cartes spéciales
    def choisir_joueur_cible(self, partie):
        """Chaîne de télévision : renvoie un autre joueur (objet Joueur) tiré au hasard."""
        return random.choice(self._autres_joueurs(partie))

    def choisir_echange(self, partie):
        """
        Centre d'affaires : renvoie (carte1, joueur2, carte2) ou None si aucun échange n'est possible.
        - carte1 appartient à l'IA, carte2 à un autre joueur
        - ni Complexe ni Monument, et chaque joueur doit en posséder au moins un exemplaire
        - on évite d'échanger deux cartes identiques (échange sans effet)
        """
        cartes_ia = [
            c for c in self._liste_cartes.values()
            if c.type not in ("Complexe", "Monument") and c.quantite > 0
        ]

        echanges = []
        for joueur2 in self._autres_joueurs(partie):
            for carte2 in joueur2.liste_cartes.values():
                if carte2.type in ("Complexe", "Monument") or carte2.quantite <= 0:
                    continue
                for carte1 in cartes_ia:
                    if carte1.nom != carte2.nom:
                        echanges.append((carte1, joueur2, carte2))

        if not echanges:
            return None
        return random.choice(echanges)
