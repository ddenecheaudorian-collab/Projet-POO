class Effets:

    @staticmethod
    def champs_de_ble(joueur,partie,roll):
        if roll==1:
            for j in partie.liste_joueur:
                carte=j.liste_cartes["Champs de Blé"]
                if carte.quantite > 0 :
                    partie.banque.donner_argent(j,carte.quantite)
                    partie.historique.append(f"Champs de Blé : Le joueur {partie.liste_joueur.index(j)+1} recoit {carte.quantite} pieces de la banque")

    @staticmethod
    def ferme(joueur,partie,roll):
        if roll==2:
            for j in partie.liste_joueur:
                carte=j.liste_cartes["Ferme"]
                if carte.quantite > 0 :
                    partie.banque.donner_argent(j,carte.quantite)
                    partie.historique.append(f"Ferme : Le joueur {partie.liste_joueur.index(j)+1} recoit {carte.quantite} pieces de la banque")

    @staticmethod
    def boulangerie(joueur,partie,roll):
        if roll==2 or roll==3:
            carte=joueur.liste_cartes["Boulangerie"]
            carte2=joueur.liste_cartes["Centre Commercial"]
            if carte.quantite > 0 :
                partie.banque.donner_argent(joueur,(1+1*carte2.est_construit)*carte.quantite)
                partie.historique.append(f"Boulangerie : Le joueur {partie.liste_joueur.index(joueur)+1} recoit {(1+1*carte2.est_construit)*carte.quantite} pieces de la banque")

    @staticmethod
    def cafe(joueur,partie,roll):
        if roll==3:
            liste_transactions = partie.nouvel_ordre_transaction(joueur)
            for j in liste_transactions:
                if j!=joueur:
                    carte=j.liste_cartes["Café"]
                    carte2=j.liste_cartes["Centre Commercial"]
                    if carte.quantite > 0 :
                        joueur.transfert(j,(1+1*carte2.est_construit)*carte.quantite,partie)
                        partie.historique.append(f"Café : Le joueur {partie.liste_joueur.index(j)+1} recoit {(1+1*carte2.est_construit)*carte.quantite} pieces de la part du joueur {partie.liste_joueur.index(joueur)+1}")
                    

    @staticmethod
    def superette(joueur, partie,roll):
        if roll==4:
            carte=joueur.liste_cartes["Supérette"]
            carte2=joueur.liste_cartes["Centre Commercial"] 
            if carte.quantite > 0 :   
                partie.banque.donner_argent(joueur,(3+1*carte2.est_construit)*carte.quantite)
                partie.historique.append(f"Supérette : Le joueur {partie.liste_joueur.index(joueur)+1} recoit {(3+1*carte2.est_construit)*carte.quantite} pieces de la banque")

    @staticmethod
    def foret(joueur, partie,roll):
        if roll==5:
            for j in partie.liste_joueur:
                carte=j.liste_cartes["Forêt"]
                if carte.quantite > 0 :
                    partie.banque.donner_argent(j,carte.quantite)
                    partie.historique.append(f"Forêt : Le joueur {partie.liste_joueur.index(j)+1} recoit {carte.quantite} pieces de la banque")

    @staticmethod
    def centre_affaire(joueur, partie,roll):
        if roll==6:
            carte=joueur.liste_cartes["Centre d'affaires"]
            if carte.quantite>0:
                carte1, joueur2, carte2 = partie.echange(joueur)
                partie.historique.append(f"Centre d'affaires : Le joueur {partie.liste_joueur.index(joueur)+1} echange la carte {carte1.nom} avec le carte {carte2.nom} du joueur {partie.liste_joueur.index(joueur2)+1} ")

    @staticmethod
    def stade(joueur, partie,roll):
        if roll==6:
            liste_transactions = partie.nouvel_ordre_transaction(joueur)
            carte=joueur.liste_cartes["Stade"]
            if carte.quantite > 0 :
                for j in liste_transactions:
                    if j!=joueur:
                        j.transfert(joueur,2*carte.quantite,partie)
                        partie.historique.append(f"Stade : Le joueur {partie.liste_joueur.index(joueur)+1} recoit {2*carte.quantite} pieces de la part du joueur {partie.liste_joueur.index(j)+1}")

    @staticmethod
    def chaine_de_television(joueur, partie,roll):
        if roll==6:
            carte=joueur.liste_cartes["Chaîne de télévision"]
            if carte.quantite > 0:
                j = partie.liste_joueur[int(input(f"Choisissez un joueur pour qu'il vous donnent l'équivalent de 5 pièces : {[i+1 for i in range(len(partie.liste_joueur)) if partie.liste_joueur[i] is not joueur]}")-1)]
                j.transfert(joueur,5*carte.quantite,partie)
                partie.historique.append(f"Chaîne de télévision : Le joueur {partie.liste_joueur.index(joueur)+1} recoit {5*carte.quantite} pieces de la part du joueur {partie.liste_joueur.index(j)+1}")

    @staticmethod
    def fromagerie(joueur, partie,roll):
        if roll==7:
            carte=joueur.liste_cartes["Fromagerie"]
            if carte.quantite > 0:
                cartes_elevage=[]
                for nom in joueur.liste_cartes:
                    if joueur.liste_cartes[nom].type=="Elevage":
                        cartes_elevage.append(joueur.liste_cartes[nom])
                S=0
                for u in cartes_elevage:
                    S+=u.quantite
                partie.banque.donner_argent(joueur,3*S*carte.quantite)
                partie.historique.append(f"Fromagerie : Le joueur {partie.liste_joueur.index(joueur)+1} recoit {3*S*carte.quantite} pieces de la banque ({S} cartes de type Elevage)")
                        
    @staticmethod
    def fabrique_de_meubles(joueur, partie,roll):
        if roll==8:
            carte=joueur.liste_cartes["Fabrique de meubles"]
            if carte.quantite > 0:
                cartes_naturel=[]
                for nom in joueur.liste_cartes:
                    if joueur.liste_cartes[nom].type=="Naturel":
                        cartes_naturel.append(joueur.liste_cartes[nom])
                S=0
                for u in cartes_naturel:
                    S+=u.quantite
                partie.banque.donner_argent(joueur,3*S*carte.quantite)
                partie.historique.append(f"Fabrique de meubles : Le joueur {partie.liste_joueur.index(joueur)+1} recoit {3*S*carte.quantite} pieces de la banque ({S} cartes de type Naturel)")

    @staticmethod
    def mine(joueur, partie,roll):
        if roll==9:
            for j in partie.liste_joueur:
                carte=j.liste_cartes["Mine"]
                if carte.quantite > 0:
                    partie.banque.donner_argent(j,5*carte.quantite)
                    partie.historique.append(f"Mine : Le joueur {partie.liste_joueur.index(j)+1} recoit {5*carte.quantite} pieces de la banque")

    @staticmethod
    def restaurant(joueur, partie,roll):
        if roll==9 or roll==10:
            liste_transactions = partie.nouvel_ordre_transaction(joueur)
            for j in liste_transactions:
                if j!=joueur:
                    carte=j.liste_cartes["Restaurant"]
                    carte2=j.liste_cartes["Centre Commercial"]
                    if carte.quantite > 0:
                        joueur.transfert(j,(2+1*carte2.est_construit)*carte.quantite,partie)
                        partie.historique.append(f"Restaurant : Le joueur {partie.liste_joueur.index(j)+1} recoit {(2+1*carte2.est_construit)*carte.quantite} pieces de la part du joueur {partie.liste_joueur.index(joueur)+1}")

    @staticmethod
    def verger(joueur, partie,roll):
        if roll==10:
            for j in partie.liste_joueur:
                carte=j.liste_cartes["Verger"]
                if carte.quantite > 0:
                    partie.banque.donner_argent(j,3*carte.quantite)
                    partie.historique.append(f"Verger : Le joueur {partie.liste_joueur.index(j)+1} recoit {3*carte.quantite} pieces de la banque")

    @staticmethod
    def marche_fruit_legume(joueur, partie, roll):
        if roll==11 or roll==12:
            carte=joueur.liste_cartes["Marché de Fruits et Légumes"]
            if carte.quantite > 0:
                cartes_agriculture=[]
                for nom in joueur.liste_cartes:
                    if joueur.liste_cartes[nom].type=="Agriculture":
                        cartes_agriculture.append(joueur.liste_cartes[nom])
                S=0
                for u in cartes_agriculture:
                    S+=u.quantite
                partie.banque.donner_argent(joueur,2*S*carte.quantite)
                partie.historique.append(f"Marché de Fruits et Légumes : Le joueur {partie.liste_joueur.index(joueur)+1} recoit {2*S*carte.quantite} pieces de la banque ({S} cartes de type Agriculture)")
                

    @staticmethod
    def gare(joueur, partie,De1,De2):
        carte=joueur.liste_cartes["Gare"]
        if carte.est_construit:
            Dem = bool(input(f"Le joueur {partie.joueur_actif} a obtenu un {De1.roll_mem} a son premier lancer, veut-il lancer un deuxième dé ? [Y/N]").lower() == "y")
            if Dem:
                De2.roll()
        
    @staticmethod
    def centre_commercial(joueur, partie, De1, De2):
       pass

    @staticmethod
    def tour_radio(joueur, partie, De1, De2):
        carte=joueur.liste_cartes["Tour Radio"]
        if carte.est_construit:
            Dem=bool(input(f"Le joueur {partie.liste_joueur.index(joueur)+1} a obtenu {De1.roll_mem,De2.roll_mem} à son lancer. Relancer les dés ? [Y/N]").lower() == "y")
            if Dem:
                De1.roll()
                if De2.roll_mem != 0 :
                    De2.roll()
    
    @staticmethod
    def parc_attraction(joueur, partie, De1, De2):
        carte=joueur.liste_cartes["Parc d'attractions"]
        if carte.est_construit and De1.roll_mem == De2.roll_mem:
            partie.joueur_actif -= 1
            partie.historique.append(f"Parc d'attractions : Le lance de dé du joueur {partie.liste_joueur.index(joueur)+1} est un double, il rejouera un tour apres celui-ci")
