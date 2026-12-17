from random import random


def bernoulli(p):
    if random() < p:
        return 1
    return 0

def non(variable):
    return 1 - variable




# Exemple à 3 noeuds A -> B -> C
# P(C = 1 | A = 1) = ?
##################

#evidence :
A = 1

p_A1 = 0.3
p_B1_given_A = {0: 0.1, 1: 0.8}
p_C1_given_B = {0: 0.2, 1: 0.9}


def p_B(b, A):
    if b == 1:
        return p_B1_given_A[A]
    return non(p_B1_given_A[A])


def p_C(c, b):
    if c == 1:
        return p_C1_given_B[b]
    return non(p_C1_given_B[b])

   
#init
B = bernoulli(p_B(1, A))
C = bernoulli(p_C(1, B))
etat = {"B": B, "C": C}

# Le voisinage de Markov de B est {A, C} (son parent A et son enfant C).
#P (B=b | A, C=c) proportionel à  P(B=b | A) × P(C=c | B=b)

def resampler_B(etat):
    poids_B0 = p_B(0, A) * p_C(etat["C"], 0)
    poids_B1 = p_B(1, A) * p_C(etat["C"], 1)
    etat["B"] = bernoulli(poids_B1 / (poids_B0 + poids_B1))


def resampler_C(etat):
    etat["C"] = bernoulli(p_C(1, etat["B"]))


resamplers = [resampler_B, resampler_C]

compteur = 0
nb_tours = 10_000
for _ in range(nb_tours):
    for resampler in resamplers:
        resampler(etat)
    compteur += etat["C"]
print(f"Gibbs pour trois noeuds en chaine: P(C=1|A=1) ~ {compteur / nb_tours:.8f}")

