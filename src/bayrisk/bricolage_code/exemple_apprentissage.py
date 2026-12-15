from random import random


def bernoulli(p):
    if random() < p:
        return 1
    return 0

def non(variable):
    return 1 - variable


# Réseau : A -> B <- C
##################

p_A1 = 0.3
p_C1 = 0.4
p_B1_given_AC = {
    (0, 0): 0.1,
    (1, 0): 0.2,
    (0, 1): 0.3,
    (1, 1): 0.4,
}


nb_echantillons = 10_000
donnees = []
for _ in range(nb_echantillons):
    a = bernoulli(p_A1)
    c = bernoulli(p_C1)
    b = bernoulli(p_B1_given_AC[(a, c)])
    donnees.append({"A": a, "B": b, "C": c})
    #print(donnees)

#Apprentissage 
##################

somme_A = 0
somme_C = 0
for donnee in donnees:
    somme_A += donnee["A"]
    somme_C += donnee["C"]
nb = len(donnees)
p_A1_appris = somme_A / nb
p_C1_appris = somme_C / nb

tas_00 = []
tas_01 = []
tas_10 = []
tas_11 = []

for donnee in donnees:
    a, b, c = donnee["A"], donnee["B"], donnee["C"]
    if (a, c) == (0, 0):
        tas_00.append(b)
    elif (a, c) == (0, 1):
        tas_01.append(b)
    elif (a, c) == (1, 0):
        tas_10.append(b)
    else:
        tas_11.append(b)

print(tas_00)

p_B1_given_AC_appris = {
    (0, 0): sum(tas_00) / len(tas_00),
    (0, 1): sum(tas_01) / len(tas_01),
    (1, 0): sum(tas_10) / len(tas_10),
    (1, 1): sum(tas_11) / len(tas_11),
}


# 3. Comparaison vrai vs appris
##################

print(f"Nombre d'échantillons : {nb_echantillons}")
print()
print(f"{'CPT':<22} {'valeur vraie':>14} {'valeur apprise':>16}")
print("-" * 54)
print(f"{'P(A=1)':<22} {p_A1:>14.4f} {p_A1_appris:>16.4f}")
print(f"{'P(C=1)':<22} {p_C1:>14.4f} {p_C1_appris:>16.4f}")
for a in [0, 1]:
    for c in [0, 1]:
        label = f"P(B=1|A={a},C={c})"
        print(f"{label:<22} {p_B1_given_AC[(a,c)]:>14.4f} {p_B1_given_AC_appris[(a,c)]:>16.4f}")
