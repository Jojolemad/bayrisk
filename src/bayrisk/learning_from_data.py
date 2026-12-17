# idem qu'exemple_apprentissage.py mais avec l'exemple A -> P <- H avec : - A = Age
#                                                                        - P = patiente atteinte de prééclampsie
#                                                                        - H = antécédents d'hypertension            
#



from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from random import random

type State = str #etats possibles d'une variable
type Node = str #nom d'une variable
type ParentConfig = tuple[State, ...] #configuration des parents : ('>35', 'present') par ex.


@dataclass
class CPT:
    """CPT pour une variable avec donc : 
        states: états possibles du noeud.
        parent_states : états possible pour chaque parent 
        table : dictionnaire qui donne pour chaque config de parents la probabilité
    """
    states: tuple[State, ...] #états de la variables
    parent_states: tuple[tuple[State, ...], ...] #états respectifs possibles des parents
    table: Mapping[ParentConfig, Sequence[float]] #dictionnaire qui donne les probas pour chaque config de parents





# def bernoulli(p, etats):
#     if random() < p:
#         return etats[0]
#     return etats[1]

#retourne un état en fonction de la config des parents et de la CPT de la var
def bernoulli2(cpt, parents):
    p = cpt.table[parents][0]
    if random() < p:
        return cpt.states[0]
    return cpt.states[1]

 # def random_state_from_cpt(cpt, parents):



 
# def non(variable):
#     return 1 - variable


##################

#Definition des CPT 
#  A -> P <- H 

#age supérieur à 35 ans : 0.6    
cpt_A = CPT(
    states=(">35", "<=35"),
    parent_states=(),
    table={(): (0.6, 0.4)},
)
# présence d'antécédents d'hypertension : 0.1
cpt_H = CPT(
    states=("present", "absent"),
    parent_states=(),
    table={(): (0.1, 0.9)},
)
#patiente atteinte de prééclampsie :
cpt_P = CPT(
    states=("atteinte", "non atteinte"),
    parent_states=(cpt_A.states, cpt_H.states),
    table={(">35", "present"): (0.8, 0.2),
            (">35", "absent"): (0.3, 0.7),
            ("<=35", "present"): (0.6, 0.4),
            ("<=35", "absent"): (0.1, 0.9)},
)



#générer un set de données :  
##################


nb_echantillons = 10_000
donnees = []
for _ in range(nb_echantillons):
    #a = bernoulli(cpt_A.table[()][0], cpt_A.states)
    #h = bernoulli(cpt_H.table[()][0], cpt_H.states)
    #p = bernoulli(cpt_P.table[(a, h)][0], cpt_P.states)
    a = bernoulli2(cpt_A, ())
    h = bernoulli2(cpt_H, ())
    p = bernoulli2(cpt_P, (a, h))
    donnees.append({"age": a, "antécédents d'hypertension": h, "prééclampsie": p})
    # print(donnees)


#Apprentissage 
##################

# donner la structure du réseau : 
# A -> P <- H
parents = {
    "age": (),
    "antécédents d'hypertension": (),
    "prééclampsie": ("age", "antécédents d'hypertension"),
}

#pour la suite pour permettre de retrouver l'ordre dans lequel les variables apparaissent
ordre1 = tuple(donnees[0].keys())


#compter les lignes pour chaque variable et chaque configuration de parents: 
def compter(donnees):
    compteur = {}
    for donnee in donnees:
        cle = tuple(donnee.values())
        if cle in compteur:
            compteur[cle] += 1
        else:
            compteur[cle] = 1
    return compteur

# .index() renvoie la position (l'indice) de la première occurrence d'un élément dans une liste en commençant à 0

#calcule de P(variable = etat | parents = parents_vals) a partir de compteur
def proba(compteur, ordre, variable, etat, parents_vals, parents):
    liste_parents = parents[variable]
    num = 0
    den = 0
    for config, n_apparitions in compteur.items():
        # verifier que la configuration des parents pour la config actuelle correspond à parents_vals
        parents_vals_ok = True
        for k in range(len(liste_parents)):
            indice_parent_k = ordre.index(liste_parents[k])
            if config[indice_parent_k] != parents_vals[k]:
                parents_vals_ok = False
        if parents_vals_ok == True:
            den = den + n_apparitions
            indice_variable = ordre.index(variable)
            if config[indice_variable] == etat:
                num = num + n_apparitions
    return num / den if den > 0 else 0

# print(proba(compter(donnees), ordre1, variable = "age", etat = ">35", parents_vals = (), parents = parents))


#Donne les cpt à partir de la structure du réseau en utilisant fonction proba



def states_from_var_and_donnee(donnees, variable):
        states = []
        for ligne in donnees:
            valeur = ligne[variable]
            if valeur not in states:
                states.append(valeur)
        states = tuple(states)
        return states

def parent_states_from_var_and_donnee(donnees, variable, parents):
    '''retourne par exemple (('>35', '<=35'), ('present', 'absent')) pour "préclampsie"'''
    liste_parents = parents[variable]
    resultat = []
    for parent in liste_parents:
        parent_states = states_from_var_and_donnee(donnees, parent)
        resultat.append(parent_states)
    return tuple(resultat)


def table_from_var_and_donnee(donnees, variable, parents):
    ''' objectif : retourner par exemple :
    table_from_var_and_donnee(donnees, "prééclampsie", parents)
    table={(">35", "present"): (0.8, 0.2),
            (">35", "absent"): (0.3, 0.7),
            ("<=35", "present"): (0.6, 0.4),
            ("<=35", "absent"): (0.1, 0.9)},
            '''
    #liste_parents = parents[variable]
    parents_states = parent_states_from_var_and_donnee(donnees, variable, parents)
    parent_states_combinations = [()]
    #parents_states : (('>35', '<=35'), ('present', 'absent'))

    for parent_states in parents_states:    #parent_states = (('>35', '<=35') ...
        new_combinations = []      
        for parent_state in parent_states:        # parent_state = '>35' ...
            for combination in parent_states_combinations: 
                new_combination = combination + (parent_state,)
                new_combinations.append(new_combination)
        parent_states_combinations = new_combinations       # parent_states_combinations = [('>35', 'present'), ('>35', 'absent'), ....


    table = {}
    compteur = compter(donnees)
    states = states_from_var_and_donnee(donnees, variable)
    for parent_config in parent_states_combinations:
        table[parent_config] = [
            tuple(proba(compteur, ordre1, variable, etat, parent_config, parents)
            for etat in states )
            ]
    # print(table)
    return table

table_from_var_and_donnee(donnees, "prééclampsie", parents)



def cpt_from_proba(donnees, parents):
    #compteur = compter(donnees)
    cpts = {}
    for variable in parents:
        states = states_from_var_and_donnee(donnees, variable)
        parent_states = parent_states_from_var_and_donnee(donnees, variable, parents)
        table = table_from_var_and_donnee(donnees, variable, parents)
        cpts[variable] = CPT(states=states, parent_states=parent_states, table=table)
    return cpts


print(cpt_from_proba(donnees, parents))
