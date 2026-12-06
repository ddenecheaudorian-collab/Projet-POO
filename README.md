# Minivilles

Projet Python du jeu **Minivilles**, réalisé par Dhaoui Mohammed Walaa - Baré Hugo - Denecheau Dorian

## 1. Organisation des fichiers

Placer les fichiers Python du projet dans un même dossier

-   `Partie.py` : gestion du déroulement de la partie, des joueurs, de la réserve et des constructions.
-   `Joueur.py` : méthodes propres à chaque joueur.
-   `Cartes.py` : définition des établissements et des monuments.
-   `Effets_Cartes.py` : effets associés aux cartes.
-   `Banque.py` : gestion de la réserve de pièces et des paiements.
-   `Tests_minivilles.py` : tests des différentes classes et méthodes

## 2. Lancer le jeu

Ouvrir un terminal dans le dossier du projet, puis exécuter :

``` bash
python Partie.py
```

Suivre ensuite les questions affichées dans le terminal pour choisir le
nombre de joueurs, le mode de jeu et le joueur qui commence.

## 3. Lancer les tests

Dans le même terminal, exécuter :

``` bash
python Tests_minivilles.py
```

Un test réussi est indiqué par `ok`. À la fin, `unittest` affiche le
nombre de tests exécutés et leur résultat. Si un test échoue, le
terminal affiche le nom du test concerné et le détail de l'erreur.

