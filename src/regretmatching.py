# Stratégie regret matching 
import numpy as np

nb_players = 8
nb_restos = 5
pos_restaurants = [(3,4),(3,7),(3,10),(3,13),(3,16)] #positions des restaurants
resto = [0,1,2,3,4] #id resto
matGains = { r1: { r2: tuple(1 if r1 != r2 else 0 for _ in range(nb_players)) for r2 in resto } for r1 in resto } #gains
regret = {j: {r : 0 for r in range(len(resto))} for j in range(nb_players)} #dictionnaire des regrets à 0 initiallement
sumStrategy = {j: {r : 0 for r in range(len(resto))} for j in range(nb_players)} #stratégies par joueur à 0 initiallement(utilisé pour calculer la stratégie moyenne)
    
def pickAction(strategy):
    ''' choisis un resto dans les choix de strategies dispo
    '''
    r = np.random.uniform(0, 1) #nb aléatoire entre 0 et 1
    cumulStrat = 0 #cumul les probabilités
    for s in strategy:
        cumulStrat += strategy[s] #ajoute proba du restau courant
        if r < cumulStrat: #si r dans l'intervalle
            return s   
    return s #retourne dernier resto par défaut
    
def cumulRegret(player_id,myAction,regret):
    ''' accumule le regret pour chaque resto, pour un choix spécifique d'actions 
    ''' 
    for r in resto :
        r2 = myAction  # restau choisit par le joueur 
        regret[player_id][r] += matGains[r][r2][player_id] - matGains[r2][r2][player_id] #met à jour le regret pour r
    return

def cumulStrategy(player_id,sumStrategy, strategy):
    ''' accumule les stratégies (pour avoir statégie moyenne)
    ''' 
    for r in resto :
        sumStrategy[player_id][r] += strategy[r] #ajoute proba actuelle à la stratégie cumul
    return

def getAvgStrategy(player_id, sumStrategies):
    '''calcule la stratégie moyenne sur toutes les itérations
    '''
    avgStrategy = {} 
    total = sum(sumStrategies[player_id].values()) #somme totale stratégies cumulées
    assert(total>0)
    avgStrategy = {r: sumStrategies[player_id][r] / total for r in sumStrategies[player_id]} #calcul stratégie moyenne
        
    return avgStrategy


def updateRegretBasedStrategy(player_id, regret):
    '''calcul de la strategie mixte proportionnelle aux regrets positifs
    on prend distribution uniforme si tous les regrets sont à 0
    '''
    myStrategy = {}         
    total = sum(max(0, regret[player_id][r]) for r in resto) #calcul somme regret positif
    if total == 0: # si tout les regrets sont nuls on utilise une strat uniforme
        myStrategy = {r: 1 / len(resto) for r in resto}
    else: #sinon strat proportionnelle à la somme des regrets
        myStrategy = {r: max(0, regret[player_id][r]) / total for r in resto} 
    print(f"Player {player_id} strategy :", myStrategy)      
    return myStrategy


def simulate(jour, player_id,verbose=False):
    myStrategy = updateRegretBasedStrategy(player_id,regret) #maj stratégie en fonction des regrets actuels
    myAction = pickAction(myStrategy)  # choix pour ajd en fonction de la stratégie
    
    # maj regrets et stratégies
    cumulRegret(player_id, myAction, regret) #calcul le regret à cette étape
    cumulStrategy(player_id,sumStrategy, myStrategy) #accumule stratégie
    
    if verbose:
        print(f"Player {player_id}, day {jour}: strategy = {myStrategy}, action = {myAction}")
        print(f"Regret: {regret[player_id]}")

    return pos_restaurants[myAction] #retourne position du restaurant choisi


