from random import random


def bernoulli(p):
    if random() < p:
        return 1
    return 0

def non(variable):
    return 1 - variable




def p_C(c, b):
    if c == 1:
        return P_C1_given_B[b]
    return non(P_C1_given_B[b])


# Exemple à 3 noeuds A <- B -> C
# P(C = 1 | A = 1) = ?
##################


#evidence :
A = 1

P_A1_given_B = {0: 0.9, 1: 0.3}

P_B1 = 0.7

P_C1_given_B = {0: 0.2, 1: 0.6}


#init
B = bernoulli(P_B1)
C = bernoulli(P_C1_given_B[B])
etat = {"B": B, "C": C}


def resampler_B(etat):
    poids_B0 = non(P_B1) * P_A1_given_B[0] * p_C(etat["C"], 0)
    poids_B1 = P_B1     * P_A1_given_B[1] * p_C(etat["C"], 1)
    etat["B"] = bernoulli(poids_B1 / (poids_B0 + poids_B1))


def resampler_C(etat):
    poids_C1 = P_C1_given_B[etat["B"]]
    poids_C0= non(P_C1_given_B[etat["B"]])
    etat["C"] = bernoulli(poids_C1 / (poids_C1 + poids_C0))



resamplers = [resampler_B, resampler_C]

compteur = 0
nb_tours = 1_000_000
for _ in range(nb_tours):
    for resampler in resamplers:
        resampler(etat)
    compteur += etat["C"]
print(f"Gibbs pour trois noeuds en V  A <- B -> C: P(C=1|A=1) ~ {compteur / nb_tours:.8f}")
