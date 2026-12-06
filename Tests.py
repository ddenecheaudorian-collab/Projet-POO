import unittest
from unittest.mock import patch

from Banque import Banque
from Cartes import Etablissement, Monument
from Joueur import Joueur
from Partie import Partie, De
from Effets_Cartes import Effets


def creer_partie(nb_joueurs=2, joueur_depart=1):
    """Crée une partie sans demander de saisie réelle au clavier."""
    reponses = [str(nb_joueurs), "n", str(joueur_depart)]
    with patch("builtins.input", side_effect=reponses):
        return Partie()


class TestBanque(unittest.TestCase):

    def test_reserve(self):
        banque = Banque(2)
        self.assertEqual(banque.reserve, {1: 30, 5: 9, 10: 9})

    def test_combinaison(self):
        banque = Banque(2)
        pieces = {1: 4, 5: 2, 10: 1}
        resultat = banque.combinaison_pieces(16, pieces)

        self.assertEqual(resultat, {1: 1, 5: 1, 10: 1})
        self.assertEqual(pieces, {1: 4, 5: 2, 10: 1})

    def test_combinaison_impossible(self):
        banque = Banque(2)
        self.assertIsNone(
            banque.combinaison_pieces(2, {1: 1, 5: 0, 10: 0})
        )

    def test_payer(self):
        banque = Banque(2)
        joueur = Joueur()

        self.assertTrue(banque.recevoir_argent(joueur, 2))
        self.assertEqual(joueur.total_argent, 1)
        self.assertEqual(banque.reserve[1], 32)

    def test_paiement_trop_cher(self):
        banque = Banque(2)
        joueur = Joueur()

        self.assertFalse(banque.recevoir_argent(joueur, 10))
        self.assertEqual(joueur.total_argent, 3)

    def test_paiement_negatif(self):
        banque = Banque(2)
        joueur = Joueur()

        with self.assertRaises(ValueError):
            banque.recevoir_argent(joueur, -1)

    def test_donner(self):
        banque = Banque(2)
        joueur = Joueur()

        self.assertTrue(banque.donner_argent(joueur, 5))
        self.assertEqual(joueur.total_argent, 8)
        self.assertEqual(banque.reserve[5], 8)

    def test_donner_negatif(self):
        banque = Banque(2)
        joueur = Joueur()

        with self.assertRaises(ValueError):
            banque.donner_argent(joueur, -1)


class TestJoueur(unittest.TestCase):

    def test_argent_depart(self):
        joueur = Joueur()
        self.assertEqual(joueur.argent, {1: 3, 5: 0, 10: 0})
        self.assertEqual(joueur.total_argent, 3)

    def test_total(self):
        joueur = Joueur()
        joueur.argent = {1: 2, 5: 1, 10: 2}
        self.assertEqual(joueur.total_argent, 27)

    def test_construire(self):
        joueur = Joueur()
        joueur.construire("Café")
        self.assertEqual(joueur.liste_cartes["Café"].quantite, 1)

    def test_transfert(self):
        partie = creer_partie()
        joueur1, joueur2 = partie.liste_joueur

        self.assertTrue(joueur1.transfert(joueur2, 2, partie))
        self.assertEqual(joueur1.total_argent, 1)
        self.assertEqual(joueur2.total_argent, 5)

    def test_transfert_tout_argent(self):
        partie = creer_partie()
        joueur1, joueur2 = partie.liste_joueur

        self.assertTrue(joueur1.transfert(joueur2, 10, partie))
        self.assertEqual(joueur1.total_argent, 0)
        self.assertEqual(joueur2.total_argent, 6)


class TestCartes(unittest.TestCase):

    def test_carte_etablissement(self):
        carte = Etablissement("Café", True)

        self.assertEqual(carte.nom, "Café")
        self.assertEqual(carte.cout_construction, 2)
        self.assertEqual(carte.type, "Restauration")
        self.assertEqual(carte.quantite, 0)
        self.assertEqual(carte.roll, [3])

    def test_construire_carte(self):
        carte = Etablissement("Café", True)
        carte.construire()
        self.assertEqual(carte.quantite, 1)

    def test_detruire_carte(self):
        carte = Etablissement("Café", True)
        carte.construire()
        carte.detruire()
        self.assertEqual(carte.quantite, 0)

    def test_detruire_carte_absente(self):
        carte = Etablissement("Café", True)

        with self.assertRaises(ValueError):
            carte.detruire()

    def test_monument(self):
        monument = Monument("Gare")

        self.assertFalse(monument.est_construit)
        monument.construire()
        self.assertTrue(monument.est_construit)
        self.assertEqual(monument.cout_construction, 4)


class TestDe(unittest.TestCase):

    def test_lancer_de(self):
        de = De()

        with patch("Partie.npr.randint", return_value=4):
            de.roll()

        self.assertEqual(de.roll_mem, 4)


class TestPartie(unittest.TestCase):

    def test_creation(self):
        partie = creer_partie(3, 2)

        self.assertEqual(len(partie.liste_joueur), 3)
        self.assertEqual(partie.joueur_actif, 1)
        self.assertFalse(partie.modeIA)
        self.assertEqual(partie.historique, [])

    def test_ordre_joueurs(self):
        partie = creer_partie(4)
        joueurs = partie.liste_joueur

        ordre = partie.nouvel_ordre_transaction(joueurs[1])

        self.assertEqual(ordre, [joueurs[1], joueurs[0], joueurs[3], joueurs[2]])
        self.assertEqual(partie.liste_joueur, joueurs)

    def test_construire_etablissement(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]

        self.assertTrue(partie.construire(joueur, "Café"))
        self.assertEqual(joueur.liste_cartes["Café"].quantite, 1)
        self.assertEqual(partie.reserve_etablissement["Café"].quantite, 5)
        self.assertEqual(joueur.total_argent, 1)

    def test_construire_monument(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        joueur.argent = {1: 4, 5: 0, 10: 0}

        self.assertTrue(partie.construire(joueur, "Gare"))
        self.assertTrue(joueur.liste_cartes["Gare"].est_construit)
        self.assertEqual(joueur.total_argent, 0)

    def test_construire_monument_deja_fait(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        joueur.argent = {1: 10, 5: 0, 10: 0}
        partie.construire(joueur, "Gare")

        with self.assertRaises(ValueError):
            partie.construire(joueur, "Gare")

    def test_construire_4_monuments(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        joueur.argent = {1: 60, 5: 0, 10: 0}

        noms = ("Gare", "Centre Commercial", "Tour Radio", "Parc d'attractions")
        for nom in noms:
            self.assertTrue(partie.construire(joueur, nom))
            self.assertTrue(joueur.liste_cartes[nom].est_construit)

    def test_victoire(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]

        for nom in ("Gare", "Centre Commercial", "Tour Radio", "Parc d'attractions"):
            joueur.liste_cartes[nom].construire()

        self.assertEqual(partie.est_finie(), (True, 1))

    def test_pas_de_vainqueur(self):
        partie = creer_partie()
        self.assertEqual(partie.est_finie(), (False, None))


class TestEffets(unittest.TestCase):

    def test_champs_de_ble(self):
        partie = creer_partie()
        joueur1, joueur2 = partie.liste_joueur
        avant1 = joueur1.total_argent
        avant2 = joueur2.total_argent

        joueur1.liste_cartes["Champs de Blé"].quantite = 1
        joueur2.liste_cartes["Champs de Blé"].quantite = 1
        Effets.champs_de_ble(joueur1, partie)

        self.assertEqual(joueur1.total_argent, avant1 + 1)
        self.assertEqual(joueur2.total_argent, avant2 + 1)
        self.assertEqual(len(partie.historique), 2)

    def test_boulangerie(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        avant = joueur.total_argent

        joueur.liste_cartes["Boulangerie"].quantite = 1
        Effets.boulangerie(joueur, partie)

        self.assertEqual(joueur.total_argent, avant + 1)
        self.assertEqual(len(partie.historique), 1)

    def test_superette_absente(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        avant = joueur.total_argent

        Effets.superette(joueur, partie)

        self.assertEqual(joueur.total_argent, avant)
        self.assertEqual(partie.historique, [])

    def test_cafe(self):
        partie = creer_partie()
        actif, adversaire = partie.liste_joueur
        adversaire.liste_cartes["Café"].quantite = 1

        Effets.cafe(actif, partie)

        self.assertEqual(actif.total_argent, 2)
        self.assertEqual(adversaire.total_argent, 4)
        self.assertEqual(len(partie.historique), 1)

    def test_stade(self):
        partie = creer_partie()
        actif, adversaire = partie.liste_joueur
        actif.liste_cartes["Stade"].quantite = 1

        Effets.stade(actif, partie)

        self.assertEqual(actif.total_argent, 5)
        self.assertEqual(adversaire.total_argent, 1)
        self.assertEqual(len(partie.historique), 1)

    def test_centre_affaires(self):
        partie = creer_partie()
        joueur1, joueur2 = partie.liste_joueur
        carte1 = joueur1.liste_cartes["Champs de Blé"]
        carte2 = joueur2.liste_cartes["Ferme"]
        carte1.construire()
        carte2.construire()
        joueur1.liste_cartes["Centre d'affaires"].quantite = 1

        # On isole l'effet du Centre d'affaires de la saisie clavier de echange().
        with patch.object(partie, "echange", return_value=(carte1, joueur2, carte2)) as echange:
            Effets.centre_affaire(joueur1, partie)

        echange.assert_called_once_with(joueur1)
        self.assertEqual(len(partie.historique), 1)
        self.assertIn("Centre d'affaires", partie.historique[0])

    def test_chaine_television(self):
        partie = creer_partie()
        joueur1, joueur2 = partie.liste_joueur
        joueur1.liste_cartes["Chaîne de télévision"].quantite = 1
        joueur2.argent = {1: 3, 5: 1, 10: 0}  # 8 pièces disponibles

        with patch("builtins.input", return_value="2"):
            Effets.chaine_de_television(joueur1, partie)

        self.assertEqual(joueur1.total_argent, 8)
        self.assertEqual(joueur2.total_argent, 3)
        self.assertEqual(len(partie.historique), 1)
        self.assertIn("Chaîne de télévision", partie.historique[0])

    def test_gare(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        partie.De1.roll_mem = 3

        with patch("builtins.input", return_value="y"), \
             patch("Partie.npr.randint", return_value=5):
            Effets.gare(joueur, partie, partie.De1, partie.De2)

        self.assertEqual(partie.De2.roll_mem, 5)

    def test_centre_commercial(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        joueur.liste_cartes["Boulangerie"].quantite = 1
        joueur.liste_cartes["Centre Commercial"].construire()
        avant = joueur.total_argent

        Effets.boulangerie(joueur, partie)

        self.assertEqual(joueur.total_argent, avant + 2)

    def test_tour_radio(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        partie.De1.roll_mem = 2
        partie.De2.roll_mem = 3

        with patch("builtins.input", return_value="y"), \
             patch("Partie.npr.randint", side_effect=[4, 6]):
            Effets.tour_radio(joueur, partie, partie.De1, partie.De2)

        self.assertEqual(partie.De1.roll_mem, 4)
        self.assertEqual(partie.De2.roll_mem, 6)

    def test_parc_sans_double(self):
        partie = creer_partie()
        joueur = partie.liste_joueur[0]
        partie.De1.roll_mem = 2
        partie.De2.roll_mem = 5
        actif_avant = partie.joueur_actif

        Effets.parc_attraction(joueur, partie, partie.De1, partie.De2)

        self.assertEqual(partie.joueur_actif, actif_avant)
        self.assertEqual(partie.historique, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
