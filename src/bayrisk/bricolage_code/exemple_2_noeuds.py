from random import random


def bernoulli(p):
    if random() < p:
        return 1
    return 0

def non(variable):
    return 1 - variable


# Exemple à deux noeuds A -> B
##################

p_A1 = 0.3                    
p_B1_given_A = {0: 0.1, 1: 0.8}


compteur = 0
nb_tours = 10_000
for _ in range(nb_tours):

    poids_A0 = non(p_A1) * p_B1_given_A[0]
    poids_A1 = p_A1 * p_B1_given_A[1]
    total = poids_A0 + poids_A1
    a = bernoulli(poids_A1 / total)
    compteur += a
print(f"Gibbs pour deux noeuds : P(A=1|B=1) ~ {compteur / nb_tours:.8f}")

