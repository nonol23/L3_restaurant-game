from main import *
import numpy as np
from search.grid2D import ProblemeGrid2D
from search import probleme
import random
import copy



def calcul_path_greedy(choix_resto, path, p,players,nb_lignes,nb_cols,strategie_joueur) :

            # -------------------------------
            # calcul A* pour chaque joueur
            # -------------------------------
            
            pos_player = players[p].get_rowcol()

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
            chemin = probleme.astar(prob, verbose=False)
    
             # Stocker le chemin dans la liste path pour le joueur p
            path[p] = chemin
            if strategie_joueur[p] == 4 :
                print("Chemin trouvé:", path[p])
                print('longueur du chemin :', len(path[p]))

def preference(pos_restaurants,nb_players):# ordre de preferences données au debut
        pref = []
        for i in range(nb_players):
            pref0 = pos_restaurants[:]
            random.shuffle(pref0)
            pref.append(pref0)
        return pref

def greedy(seuil, prefResto, path, player, idx, idx2, choix_resto, installee, nb_players_in_resto, players, nb_lignes, nb_cols, strategie_joueur):
    path_before = copy.deepcopy(path)
    print("prefResto[player]", prefResto[player])
    print("nb_players_in_resto(idx) : ", nb_players_in_resto(idx2))

    next_idx = idx + 1
    seuil_avant = nb_players_in_resto(idx2) - 1  
    actuel = prefResto[player][idx]
    
    # si le joueur est déjà dans installé, il ne bouge pas
    if installee[player]:
        print(f"Le joueur {player} est déjà installé et ne bougera pas.")
        return False  # Le joueur ne change pas de chemin

    # si le nombre de joueurs, avant que le joueur actuel vient, est inférieur au seuil, il peut rester
    if seuil_avant < seuil:
        print(f"Le joueur {player} est installé dans le restaurant {actuel}.")
        installee[player] = True  # il s'installe
        return False  # le joueur ne change pas de chemin

    # si le seuil est dépassé
    # qu'il n'a pas encore parcouru tous les restaurants, il va au suivant de sa liste de pref
    if seuil_avant >= seuil:
        if next_idx < len(prefResto[player]):
            next_resto = prefResto[player][next_idx]
            print(f"Le joueur {player} quitte le restaurant {actuel} pour aller au {next_resto}.")

            # Mise à jour du restaurant du joueur
            choix_resto[player] = next_resto
            calcul_path_greedy(choix_resto, path, player, players, nb_lignes, nb_cols, strategie_joueur)

            # Si le chemin a été modifié, on le notifie
            if path != path_before:
                print(f"Le path a été modifié pour le joueur {player}.")
            return True  # Changement de chemin
        else:
            installee[player] = True
            return False
    else:
        # Le joueur reste dans son restaurant actuel
        print(f"Le joueur {player} reste dans le restaurant {actuel}.")
        installee[player] = True  # Il est maintenant installé ici
        return False  # Aucun changement de chemin