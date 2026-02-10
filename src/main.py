# -*- coding: utf-8 -*-

# Nicolas, 2024-02-09
from __future__ import absolute_import, print_function, unicode_literals

import random 
import numpy as np
import sys
from itertools import chain
import copy


import pygame

from pySpriteWorld.gameclass import Game,check_init_game_done
from pySpriteWorld.spritebuilder import SpriteBuilder
from pySpriteWorld.players import Player
from pySpriteWorld.sprite import MovingSprite
from pySpriteWorld.ontology import Ontology
import pySpriteWorld.glo

from search.grid2D import ProblemeGrid2D
from search import probleme
from fictitious import fictitious
from regretmatching import *
import greedy
import numpy as np


#--------------------------------------------------------------
#-------------- Faire des cartes ou des graphes ---------------
#--------------------------------------------------------------


# ---- ---- ---- ---- ---- ----
# ---- Main                ----
# ---- ---- ---- ---- ---- ----

game = Game()

def init(_boardname=None):
    global player,game
    name = _boardname if _boardname is not None else 'restaurant-map2'
    #game = Game('./Cartes/' + name + '.json', SpriteBuilder)
    game = Game('Cartes/' + name + '.json', SpriteBuilder)
    game.O = Ontology(True, 'SpriteSheet-32x32/tiny_spritesheet_ontology.csv')
    game.populate_sprite_names(game.O)
    game.fps = 40#5  # frames per second
    game.mainiteration()
    player = game.player

def main(nb_jours, strategie1, strategie2 = 0):

    #for arg in sys.argv:
    iterations = 40 # nb de pas max par episode
    if len(sys.argv) == 2:
        iterations = int(sys.argv[1])
    print ("Iterations: ")
    print (iterations)

    init()

    
        
    #-------------------------------
    # Initialisation
    #-------------------------------

    nb_lignes = game.spriteBuilder.rowsize
    nb_cols = game.spriteBuilder.colsize
    assert nb_lignes == nb_cols # a priori on souhaite un plateau carre
    lMin=2  # les limites du plateau de jeu (2 premieres lignes utilisees pour stocker les objets)
    lMax=nb_lignes-2
    cMin=2
    cMax=nb_cols-2


    players = [o for o in game.layers['joueur']]
    nb_players = len(players)

    pos_restaurants = [(3,4),(3,7),(3,10),(3,13),(3,16)] # 5 restaurants positionnes
    nb_restos = len(pos_restaurants)

    strategie_joueur = []
    if strategie1 != 0 and strategie2 != 0:
        strategie_joueur = [strategie1]*4 + [strategie2]*4
        #strategie_joueur = [strategie1] + [strategie2]*(nb_players-1)
    else :
        strategie_joueur = [strategie1]*(nb_players)
    print("strategie_joueur : ", strategie_joueur)

    #capacite = [ random.randint(1,3) for i in range(nb_restos)]
    capacite = [1,1,1,1,1]
    print("capacite initial : ",capacite)

    score = [0]*nb_players

    def total_score(score):
        return np.sum(score)
    
    #-------------------------------
    # Initialisation par strategie
    #-------------------------------

    if strategie1 == 1 or strategie2 == 1:
        print()
        print("-------------------------------------------")
        print("-----------  Aléatoire   ------------------")
        print("-------------------------------------------")
        print()
    
    choix_fixe = []
    if strategie1 == 2 or strategie2 == 2:
        print()
        print("-------------------------------------------")
        print("----------------  Tetu   ------------------")
        print("-------------------------------------------")
        print()

        choix_fixe = [random.choice(pos_restaurants) for _ in range(nb_players)]

    if strategie1 == 3 or strategie2 == 3:
        print()
        print("-------------------------------------------")
        print("-----------  Stochatique   ----------------")
        print("-------------------------------------------")
        print()

    if strategie1 == 4 or strategie2 == 4:
        print()
        print("-------------------------------------------")
        print("---------------  Greedy   -----------------")
        print("-------------------------------------------")
        print()

    
    if strategie1 == 5 or strategie2 == 5:
        print()
        print("-------------------------------------------")
        print("-----------  Fictitious Play   ------------")
        print("-------------------------------------------")
        print()

    resto = [0,1,2,3,4]
    matGains = { r1: { r2: tuple(1 if r1 != r2 else 0 for _ in range(nb_players)) for r2 in resto } for r1 in resto }
    apriori = [{r: 1 for r in resto} for _ in range(nb_players)]
    nbObservations = [sum (apriori[i].values()) for i in range(nb_players)]      
    observations = apriori.copy()

    if strategie1 == 6 or strategie2 == 6:
        print()
        print("-------------------------------------------")
        print("-----------  Regret Matching   ------------")
        print("-------------------------------------------")
        print()
        resto = [0,1,2,3,4]
        matGains = { r1: { r2: tuple(1 if r1 != r2 else 0 for _ in range(nb_players)) for r2 in resto } for r1 in resto }
        regret = {j: {r : 0 for r in range(len(resto))} for j in range(nb_players)}
        sumStrategy = {j: {r : 0 for r in range(len(resto))} for j in range(nb_players)}

    #-------------------------------
    # Fonctions permettant de récupérer les listes des coordonnées
    # d'un ensemble d'objets ou de joueurs
    #-------------------------------

    def item_states(items):
        # donne la liste des coordonnees des items
        return [o.get_rowcol() for o in items]

    def player_states(players):
        # donne la liste des coordonnees des joueurs
        return [p.get_rowcol() for p in players]


    #-------------------------------
    # Rapport de ce qui est trouve sut la carte
    #-------------------------------
    print("lecture carte")
    print("-------------------------------------------")
    print('joueurs:', nb_players)
    print("restaurants:",nb_restos)
    print("lignes:", nb_lignes)
    print("colonnes:", nb_cols)
    #print("coup_files:",nb_coupe_files)
    print("-------------------------------------------")

    #-------------------------------
    # Carte demo 
    # 8 joueurs
    # 5 restos
    #-------------------------------

        
    #-------------------------------

    #-------------------------------
    # Fonctions definissant les positions legales et placement aléatoire
    #-------------------------------


    def legal_position(pos):
        row,col = pos
        # une position legale est dans la carte et pas sur un objet deja pose ni sur un joueur ni sur un resto
        return ((pos not in item_states(coupe_files)) and (pos not in player_states(players)) and (pos not in pos_restaurants) and row>lMin and row<lMax-1 and col>=cMin and col<cMax)

    def draw_random_location():
        # tire au hasard un couple de positions permettant de placer un item
        while True:
            random_loc = (random.randint(lMin,lMax),random.randint(cMin,cMax))
            if legal_position(random_loc):
                return(random_loc)

    def players_in_resto(r):
        """
        :param r: id of the resto
        :return: id of players in resto
        """
        are_here = []
        pos = pos_restaurants[r]
        for i in range(0,nb_players):
            if players[i].get_rowcol() == pos:
                are_here.append(i)
        return are_here

    def nb_players_in_resto(r):
        """
        :param r: id of resto
        :return: int number of players currently here
        """
        return len(players_in_resto(r))
    
    def player_in_which_resto(p,pos_restaurants):
        print("players[p].get_rowcol() :",players[p].get_rowcol())
        for elem in pos_restaurants:
            if players[p].get_rowcol() == elem:
                
                return pos_restaurants.index(elem)
    
    def calcul_path(choix_resto, path, p) :

            # -------------------------------
            # calcul A* pour chaque joueur
            # -------------------------------
            print("Going to ", choix_resto[p])
            pos_player = (x_init,y_init[p])
            print("Starting from ", pos_player)

            g = np.ones((nb_lignes, nb_cols), dtype=bool)  # une matrice remplie par defaut a True

            for i in range(nb_lignes):  # on exclut aussi les bordures du plateau
                g[0][i] = False
                g[1][i] = False
                g[nb_lignes - 1][i] = False
                g[nb_lignes - 2][i] = False
                g[i][0] = False
                g[i][1] = False
                g[i][nb_lignes - 1] = False
                g[i][nb_lignes - 2] = False
            prob = ProblemeGrid2D(pos_player, choix_resto[p], g, 'manhattan')
            path.append(probleme.astar(prob, verbose=False))
            print("Chemin trouvé:", path[p])
            print('longueur du chemin :', len(path[p]))

    


    def choix_resto_alea(choix_resto, path) :
        for p in range(0,nb_players):
            print("Player ", p)
            choix_resto.append(pos_restaurants[random.randint(0, nb_restos-1)])
                
            calcul_path(choix_resto,path,p)   
    
    def stochatique(nb_resto):
        # Générer nb_restos valeurs aléatoires entre 0 et 1
        probabilites = [random.random() for _ in range(nb_resto)]
        somme = sum(probabilites)
        normalisation = [p / somme for p in probabilites]
        return normalisation
    

    #-------------------------------

    for jour in range(nb_jours):  # Boucle sur plusieurs journées
        print(f"\n----- JOURNÉE {jour + 1} -----")
        priorite = []

        coupe_files = [o for o in game.layers["ramassable"]] # a utiliser dans le cas de la variante coupe-file
        nb_coupe_files= len(coupe_files)

        prefResto = greedy.preference(pos_restaurants,nb_players)
        installee = nb_players * [False]

        #-------------------------------
        # On place tous les coupe_files du bord au hasard
        #-------------------------------
                        
        for o in coupe_files:
            (x1,y1) = draw_random_location()
            o.set_rowcol(x1,y1)
            game.mainiteration()

        #-------------------------------
        # On place tous les joueurs au hasard sur la ligne du bas
        #-------------------------------

        y_init = [3,5,7,9,11,13,15,17]
        x_init = 18
        random.shuffle(y_init)
        for i in range(0,nb_players):
            players[i].set_rowcol(x_init,y_init[i])
            game.mainiteration()


        # -------------------------------
        # Strategie aleatoire
        # Mise en place des choix de restaurant
        # calcul A* pour chaque joueur
        # -------------------------------

        choix_resto=[]
        path = []
        proba_resto = stochatique(nb_restos)
        print("proba_resto : ", proba_resto)

        for p in range(0,nb_players):
            print("Player ", p)
            if strategie_joueur[p] == 1 : # aleatoire
                choix_resto.append(pos_restaurants[random.randint(0, nb_restos-1)])
            elif strategie_joueur[p] == 2 : # tetu
                choix_resto.append(choix_fixe[p])
            elif strategie_joueur[p] == 3 : #stochatique
                choix_resto.append(random.choices(pos_restaurants, weights=proba_resto)[0])
            elif strategie_joueur[p] == 4 : #greedy
                choix_resto.append(prefResto[p][0])
            elif strategie_joueur[p] == 5 : # fictitious
                action = fictitious(p, observations)
                choix_resto.append(action)
                
            elif strategie_joueur[p] == 6 : # regretmatching
                choix_resto.append(simulate(jour,p, True))
            print("Going to ", choix_resto[p])
            pos_player = (x_init,y_init[p])
            print("Starting from ", pos_player)

            indice = pos_restaurants.index(choix_resto[p])
            print(indice)
            observations[p][indice] += 1
            print("obs", observations)
            nbObservations[p] += 1 
            calcul_path(choix_resto,path,p)


        #-------------------------------
        # Boucle principale de déplacements 
        #-------------------------------

        indices = {j: 0 for j in range(nb_players)}  # dictionnaire pour stocker les indices de parcours de chaque joueur
        i = 0
        while i < iterations:
            for j in range(nb_players):
                if indices[j] < len(path[j]):  # si le joueur n'a pas encore terminé son chemin
                    row, col = path[j][indices[j]]
                    for o in coupe_files:
                        if o.get_rowcol() == (row, col) and j not in priorite:
                            print("Objet rencontré")
                            priorite.append(j)
                            o.set_rowcol(-10, -10)
                            coupe_files.remove(o)
                            game.mainiteration()
                    players[j].set_rowcol(row, col)
                    indices[j] += 1  # passer à la prochaine étape du chemin
                #il est arrivé au restaurant qu'il voulait et il utilise greedy
                elif strategie_joueur[j] == 4 and players[j].get_rowcol() == path[j][-1]:
                    indice = player_in_which_resto(j, prefResto[j])
                    indice2 = player_in_which_resto(j, pos_restaurants)
                    #on modifie son chemin, destination le restaurant suivant
                    chemin_modifie = greedy.greedy(2, prefResto, path, j, indice, indice2, choix_resto, installee,nb_players_in_resto,players,nb_lignes,nb_cols,strategie_joueur)
                    if chemin_modifie:
                        indices[j] = 0  # réinitialiser l'indice pour ce joueur seulement
            i += 1
            game.mainiteration()

        # -------------------------------
        # Calcul des scores
        # -------------------------------

        # calcul du nombre de joueurs sur chaque resto

        attendance = [0]*nb_restos
        for r in range(0,nb_restos):
            attendance[r]=nb_players_in_resto(r)

        print("nb_players_in_resto :",attendance)


        # calcul du service et points
        #TODO

        def calcul_points_joueur(score, priorite):
            for resto in range(nb_restos):  # pour chaque restaurant
                nbj = nb_players_in_resto(resto)  # nombre de joueurs dans le resto
                capacite_restante = capacite[resto]  # on travaille avec une copie

                print("-------------------------------------------")
                print(f"Restaurant {resto} | Joueurs: {nbj} | Capacité: {capacite_restante}")
                print("-------------------------------------------")

                if nbj == 0 or capacite_restante == 0:  # si pas de joueurs ou capacité à 0
                    continue

                list_players = players_in_resto(resto)  # récupérer la liste des joueurs
                print("Joueurs dans le restaurant :", list_players)

                # liste des joueurs prioritaires ayant le coupe-file
                joueurs_prio = [j for j in priorite if j in list_players]
                nb_prio = len(joueurs_prio)

                if nb_prio > 0:
                    if nb_prio <= capacite_restante: #si le nombre de prioritaires est inferieur ou égale à la capacité du restaurant
                        # on sert tous les joueurs
                        for joueur in joueurs_prio:
                            print(f"{joueur} est prioritaire et servi.")
                            score[joueur] += 1
                            capacite_restante -= 1  # on décrémenter la capacité restante
                            list_players.remove(joueur)  # on retirer le joueur servi
                            priorite.remove(joueur)  # on retirer le coupe-file utilisé
                    else:
                        # si le nombre de prioritaires est superieur à la capacité du restaurant
                        # il y a une sélection aléatoire parmi eux
                        joueurs_servis = random.sample(joueurs_prio, capacite_restante)
                        for joueur in joueurs_servis:
                            print(f"{joueur} est prioritaire et servi (tirage au sort).")
                            score[joueur] += 1
                            capacite_restante -= 1  
                            list_players.remove(joueur)
                            priorite.remove(joueur)

                # traitement des joueurs non prioritaires
                if capacite_restante > 0 and len(list_players) > 0:
                    joueurs_servis = random.sample(list_players, min(capacite_restante, len(list_players)))
                    for joueur in joueurs_servis:
                        print(f"{joueur} est servi aléatoirement.")
                        score[joueur] += 1
                        capacite_restante -= 1  
                        list_players.remove(joueur)

                print("Capacité restante après service :", capacite_restante)
                print("Score mis à jour :", score)

        calcul_points_joueur(score,priorite)

        print(f"total score : {total_score(score)} ")
    pygame.quit()

    
    #-------------------------------

    
   

if __name__ == '__main__':
    main(30,4,6)