#Exercice 11 – Opérateurs logiques
#Déclarer age = 22, a_un_bac = True et est_inscrit = False.
#Afficher le résultat des expressions : age >= 18 and a_un_bac, age >= 18 or est_inscrit, not est_inscrit.
#Observer la différence entre les opérateurs and, or et not.

age = 22
a_un_bac = True
est_inscrit = False

print("age >= 18 and a_un_bac :",age >= 18 and a_un_bac)
print("age >= 18 or est_inscrit :",age >= 18 or est_inscrit)
print("not est_inscrit :",not est_inscrit)


#1. L'opérateur and (ET)
#Les deux conditions doivent être vraies pour obtenir True.
#2. L'opérateur or (OU)
#Il suffit qu'une seule condition soit vraie pour obtenir True.
#3. L'opérateur not (NON)
#Il inverse le résultat : True devient False et False devient True.

