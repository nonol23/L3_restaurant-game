# Rapport de projet

## Groupe 1
* LABIAD Noriane
* ZHANG Elodie

## Description des choix importants d'implémentation

Concernant les restaurants, chacun possède une capacité limitée, c'est-à-dire qu'ils ne peuvent servir qu'un certain nombre de joueurs. Si un restaurant atteint sa capacité maximale, les joueurs supplémentaires ne seront pas servis. 

Au niveau des joueurs, ils disposent de plusieurs stratégies de déplacement pour choisir un restaurant. De plus, certains joueurs ont accès à des coupe-files, qui leur permettent d'être prioritaires une fois arrivés au restaurant de leur choix, garantissant ainsi qu'ils seront servis même si le restaurant est saturé.

Au niveau des stratégies, nous avons implémenté celles demandées en suivant les explications du cours. Pour certaines stratégies, comme Fictitious Play ou Regret Matching, nous avons utilisé un dictionnaire de gains pour stocker les gains potentiels en fonction des choix des autres joueurs, ainsi qu'une liste a priori pour conserver l'historique des choix des tours précédents pendant une partie.  
La stratégie Greedy est composée de deux fonctions, une pour déterminer le chemin entre sa position actuelle et le prochain restaurant où elle souhaite aller. L’autre fonction pour déterminer si elle s’installe dans le restaurant où elle se trouve actuellement.

Pour rendre le code compréhensible, nous avons décidé d'implémenter la plupart des stratégies dans des fonctions et de coder Greedy, Fictitious Play et Regret Matching dans d’autres fichiers .py . Cela permet de structurer le code de manière claire et de faciliter la lecture dans la fonction principale (main).


## Description des stratégies proposées

**Stratégie aléatoire** : Le joueur choisit un restaurant au hasard parmi les options disponibles.

**Stratégie têtu** : Le joueur choisit un restaurant de manière fixe et garde ce choix durant toute la partie.

**Stratégie stochastique** : Le joueur choisit un restaurant en fonction de probabilités prédéfinies sur les restaurants au début de la partie.

**Stratégie greedy** : Le joueur choisit le restaurant qui maximise ses chances d'être servi, en tenant compte de la capacité des restaurants et des autres joueurs. Si le seuil de capacité est atteint, il se déplace vers un autre restaurant.

**Stratégie fictitious play** : Le joueur choisit un restaurant en fonction des observations passées des autres joueurs.

**Stratégie regret matching** : Le joueur choisit un restaurant en fonction des regrets de ses décisions passées. Il essaie de minimiser ses regrets en ajustant ses choix.

## Description des résultats

Pour comparer les résultats, nous avons utilisé 2 façons de faire, dans un premier temps nous avons fait du 1 vs 7 donc un joueur qui utilise une certaine stratégie et les 7 autres qui utilisent une autre. Et dans un second temps nous avons fait du 4 vs 4 donc 4 joueurs qui utilisent une stratégie et les 4 autres utilisent une autre.

**1 vs 7**

Nous avons fait 10 parties pour chaque test, avec un nombre de jours égal à 100, nous avons gardé une capacité fixe pour les restaurants qui est [1,1,1,1,1] respectivement pour les restaurants 1, 2, 3, 4 et 5. De plus, pour la stratégie greedy, nous avons utilisé un seuil de 2.

(les tableaux sont disponibles dans le fichier "rapport_tableaux.pdf")
Après ses tests, on a conclut certaines choses pour chaque stratégie : 

La **stratégie aléatoire** n'est pas très performante lorsqu'elle est utilisée seule. Cependant, elle obtient de meilleurs résultats en groupe, car plus de personnes adoptent cette approche, ce qui augmente les chances d'être servi de manière équitable. En effet, lorsque plusieurs joueurs choisissent aléatoirement, la répartition des chances entre les restaurants devient plus équilibrée.

Les résultats de la **stratégie têtue** dépendent fortement de la capacité du restaurant choisi et du nombre de joueurs qui l’ont choisi au premier tour.  

La **stratégie stochastique** repose sur des probabilités attribuées aux restaurants. Elle n'est pas très performante en groupe, car la répartition probabiliste peut entraîner des surcharges dans certains restaurants. En revanche, elle fonctionne mieux en solo, où elle peut maximiser ses chances.

La **stratégie greedy** est performante à la fois en solo et en groupe. Cela s'explique par son mécanisme de seuil : si le seuil de capacité d'un restaurant est atteint, le joueur se déplace vers un autre restaurant pour maximiser ses chances d'être servi. Cette flexibilité lui permet de s'adapter dynamiquement, que ce soit en solo ou en groupe.

La **stratégie fictitious play** est très performante. Elle se débrouille bien à la fois en solo et en groupe. En groupe, tous les joueurs s'adaptent de la même manière en fonction des choix passés de lui et des autres joueurs. Cela permet donc de ne pas avoir de surcharge dans les restaurants. En solo, elle est d’autant plus efficace face à des choix fixés, c’est pourquoi elle se débrouille très bien face à têtu. 

La **stratégie regret matching** performe assez bien à la fois en solo et en groupe. Contrairement à la fictitious play, elle s'adapte en fonction de ses propres choix et non en fonction des autres joueurs. Cette indépendance peut lui permettre parfois de mieux gérer les situations où les ressources sont limitées, ce qui en fait une stratégie flexible et efficace dans divers contextes.


Si l'on devait faire un "classement" des meilleures stratégies après ses tests :  

Solo : 
1) Greedy 
2) Têtu 
3) Fictitious Play
4) Stochastique
5) Regret Matching 
6) Aléatoire

En groupe : 
1) Fictitious Play
2) Greedy
3) Regret Matching
4) Tétu
5) Aléatoire
6) Stochastique 



**4 vs 4**

Nous avons fait 10 parties pour chaque test, avec un nombre de jours égal à 100, nous avons gardé une capacité fixe pour les restaurants qui est [1,1,1,1,1] respectivement pour les restaurants 1, 2, 3, 4 et 5. De plus, pour la stratégie greedy, nous avons utilisé un seuil de 1 et de 2.

Après ses tests, on a conclut certaines choses pour chaque stratégie : 

La **stratégie aléatoire** est très performante en 4 contre 4. Son efficacité s'explique par son imprévisibilité, qui empêche les adversaires d'exploiter des schémas répétitifs. Contrairement aux stratégies déterministes ou adaptatives, qui peuvent être anticipées et contrées, la stratégie aléatoire maintient un équilibre face à diverses approches en évitant d'être prévisible.

La **stratégie têtue**, qui consiste à toujours choisir le même restaurant, est en milieu de classement. Sa performance dépend fortement de la capacité du restaurant choisi et du nombre de joueurs qui s'y trouvent. Si le restaurant est sous-fréquenté, la stratégie peut être avantageuse, permettant au joueur de s'installer sans concurrence. Cependant, son efficacité est limitée par le fait qu'elle manque de flexibilité. Si d'autres joueurs ayant la même stratégie ou non choisissent le même restaurant, cela réduit ses chances d’être servi. 

La **stratégie stochastique** est faible dans un scénario où 4 personnes utilisent la même stratégie et un autre groupe de 4 utilise une stratégie différente. Lorsque tous les joueurs d'un groupe adoptent la même stratégie stochastique, leurs choix deviennent similaires et moins diversifiés, ce qui peut entraîner une prévisibilité dans leur comportement. Les stratégies plus réactives, comme Greedy ou Regret Matching, qui s'ajustent aux choix des autres joueurs, ont un avantage sur la stratégie stochastique.

La **stratégie Greedy** est très efficace, car en appliquant un seuil prédéfini, elle ne choisit que les restaurants où ce seuil n'est pas dépassé. Cela augmente ses chances d’être servi. Son efficacité est particulièrement marquée lorsque d’autres joueurs ont déjà pris place, lui permettant ainsi d’évaluer la situation avant de décider de rester ou de chercher un restaurant moins occupé. Cependant, elle peut devenir inefficace si elle s'installe trop tôt, car d'autres joueurs peuvent ensuite choisir le même restaurant, réduisant ainsi ses chances d’être servie.  Cette stratégie est donc performante contre tous types d'adversaires, qu'ils utilisent une stratégie différente ou identique. Son adaptabilité lui permet de tirer parti des choix des autres joueurs, maximisant ainsi ses chances d’être servi, quelle que soit la répartition des stratégies en jeu. Un seuil trop petit (égale à 1), peut lui être défavorable, car le joueur n'a pas encore tout parcouru à la fin de la journée.

La **stratégie Fictitious Play** est en première position car elle repose sur un processus d'adaptation continu, en tirant parti des observations passées pour ajuster la stratégie en conséquence, ce qui lui permet d'optimiser ses gains à long terme.

La **stratégie de Regret Matching** ajuste ses choix en fonction des erreurs passées, ce qui lui permet de mieux réagir aux comportements des autres joueurs. Dans un environnement 4 vs 4, cette stratégie est plus efficace que Stochastique.

Classement pour 4VS4:

avec greedy seuil = 1 :
1) Fictitious Play
2) Aléatoire
3) Têtu
4) Regret Matching
5) Greedy
6) Stochastique


avec greedy seuil = 2 :
1) Fictitious Play
2) Greedy
3) Aléatoire
4) Têtu
5) Regret Matching
6) Stochastique




## Conclusion générale 

En résumé, les stratégies adaptatives comme **Greedy** et **Fictitious Play** sont les plus performantes dans divers contextes grâce à leur flexibilité, tandis que les stratégies aléatoires (**Aléatoire** et **Stochastique**) sont moins efficaces, car elles manquent de réactivité face aux choix des autres joueurs. La stratégie **Regret Matching**, bien qu'adaptative, met plus de temps à trouver un équilibre, surtout face à d'autres joueurs qui n'ont pas la même stratégie qu'elle. La performance des stratégies dépend donc fortement du contexte.



