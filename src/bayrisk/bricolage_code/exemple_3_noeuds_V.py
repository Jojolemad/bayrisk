from random import random


def bernoulli(p):
    if random() < p:
        return 1
    return 0

def non(variable):
    return 1 - variable



# Exemple à 3 noeuds A -> B <- C
# P(C = 1 | A = 1) = ?
##################


#evidence :
A = 1

p_A1 = 0.3
p_B1_given_AC = {
    (0, 0) : 0.1,
    (1, 0) : 0.2,
    (0, 1) : 0.3,
    (1, 1) : 0.4
    }

p_C1 = 0.4

def p_B_given_AC(b, A, C):
    if b == 1:
        return p_B1_given_AC[(A, C)]
    return non(p_B1_given_AC[(A, C)])   

    
#init
C = bernoulli(p_C1)
B = bernoulli(p_B_given_AC(1, A, C))
etat = {"B": B, "C": C}


def resampler_B(etat):
    etat["B"] = bernoulli(p_B_given_AC(1, A, etat["C"]))


def resampler_C(etat):
    poids_C1 = p_C1 * p_B_given_AC(etat["B"], A, 1)
    poids_C0= non(p_C1)* p_B_given_AC(etat["B"], A, 0) 
    etat["C"] = bernoulli(poids_C1 / (poids_C0 + poids_C1))


resamplers = [resampler_B, resampler_C]

compteur = 0
nb_tours = 1_000_000
for _ in range(nb_tours):
    for resampler in resamplers:
        resampler(etat)
    compteur += etat["C"]
print(f"Gibbs pour trois noeuds en V  A -> B <- C: P(C=1|A=1) ~ {compteur / nb_tours:.8f}")



