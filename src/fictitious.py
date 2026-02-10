#fictitious play

nb_players = 8
nb_restos = 5
resto = [0,1,2,3,4]
matGains = { r1: { r2: tuple(1 if r1 != r2 else 0 for _ in range(nb_players)) for r2 in resto } for r1 in resto } #gains possibles
apriori = [{r: 1 for r in resto} for _ in range(nb_players)] #apriori (historique des choix)
nbObservations = [sum (apriori[i].values()) for i in range(nb_players)]
observations = apriori.copy()
pos_restaurants = [(3,4),(3,7),(3,10),(3,13),(3,16)]
    
def fictitious(player_id, observations):
    gains_esperes = {r: 0 for r in resto}  # Gains espérés pour chaque restaurant
    print(f"\nJoueur {player_id}", end=" | ")
    
    # calcul des gains esperes pour chaque restaurant
    for r in resto:
        for j in range(nb_players):  #par rapport aux choix des autres joueurs 
            if j != player_id:  
                for r2 in resto : 
                    proba = observations[j][r2] / nbObservations[j] #proba que j choisisse r2
                    gains_esperes[r] += proba * matGains[r][r2][player_id]  # gain espéré contre j
        
        print(f"Gain espéré pour {r}: {gains_esperes[r]:.2f}", end=" | ")
    
    
    bestAction = max(gains_esperes, key=gains_esperes.get) #recupere le resto avec le meilleur gain espéré  
    return pos_restaurants[bestAction]  # retourne la position du restaurant choisi
      
        
        
        
        
        
        
        
        
        

        
