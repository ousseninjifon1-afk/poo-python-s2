from datetime import date
from equipement import Equipement
e1 = Equipement("E01","Ordinateur", date(2024,3,15))
e2= Equipement("E02","Imprimante",date(2025,1,10))
e3= Equipement("E03","Routeur",date(2023,6,20))
e4= Equipement("E04","Serveur",date(2022,9,5))
parc=[e1,e2,e3,e4]
def chercher_equipement(parc, identifiant):
    for equipement in parc:
        if equipement.identifiant == identifiant:
            return equipement
    return None
def compter_par_etat(parc):
    compteurs = {}
    for equipement in parc:
        etat = equipement.etat
        compteurs[etat] = compteurs.get(etat, 0) + 1
    return compteurs
print(e1)
print(e2)
print(e3)
print(e4)
print(chercher_equipement(parc, "E03"))
print(compter_par_etat(parc))
def main():
    print("=== PARC INFORMATIQUE ===")
    for equipement in parc:
        print(equipement)

    print("\n=== MISE EN PANNE ===")
    equipement = chercher_equipement(parc, "E03")
    equipement.changer_etat("en panne")
    print(equipement)

    print("\n=== VERIFICATION DE LA PANNE ===")
    print(equipement.est_en_panne())
    print("\n=== GARANTIE EXPIREE ===")
    aujourd_hui = date.today()

    for equipement in parc:
        if equipement.garantie_expiree(aujourd_hui):
            print(equipement, "| Anciennete :", equipement.anciennete(aujourd_hui), "jours")
if __name__ == "__main__":
     main()
print("\n=== COMPTAGE PAR ETAT ===")
print(compter_par_etat(parc))
e1.changer_etat("cassé")
print(e1)