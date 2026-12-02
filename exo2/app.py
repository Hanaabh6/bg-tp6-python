# liste de dictionnaires (vu dans le slide 32 et 33)
C = [
    {"nom": "compte1", "solde": 1000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 2000}
]
# fonction avec paramètres et return (vu dans le slide 40),Le typage (c: dict, somme: float) est vu dans le slide 42
def deposer(c: dict, somme: float):
# opérateurs et conditions (vu dans le slide 34 et 35)
    if somme > 0:                
        c["solde"] = c["solde"] + somme
    return {"compte": c["nom"], "solde": c["solde"]}
# on utilise une fonction (vu dans le slide 40)
def retirer(c: dict, somme: float):      
# opérateurs et conditions (vu dans le slide 34 et 35)
    if somme > 0 and somme <= c["solde"]:    
        c["solde"] = c["solde"] - somme
    else:
        print("Retrait impossible")
    return {"compte": c["nom"], "solde": c["solde"]}
 # fonction et return(vu dans le slide 40)
def afficher(c:list):      
    total = 0
# Ici on utilise la boucle for(vu dans le slide 38)
    for compte in c:      
        total = total + compte["solde"]
    return {"total":total}
# Slide 31 : ici on utilise un dictionnaire
def filtre1000(c: list):
    resultat = []
# Ici on utilise la boucle for( vu dans le slide 38)
    for compte in c:       
# condition (vu dans le slide 35)               
        if compte["solde"] >= 1000: 
# ici on utilise append() ( vu dans le slide 27)   
            resultat.append({         
                "compte": compte["nom"],
                "solde": compte["solde"]
            })
    return resultat
def trier(c: list):
# fonction lambda (vu dan sle slide 42)
    triee = sorted(c, key=lambda x: x["solde"], reverse=True) 
    resultat = []
    for compte in triee:
        resultat.append({
            "compte": compte["nom"],
            "solde": compte["solde"]
        })
    return resultat
# point d'entrée du programme (slide 55)
if __name__ == "__main__":
    print(deposer(C[0], 500))
    print(retirer(C[1], 200))
    print(retirer(C[1], 9999999))
    print(deposer(C[2], -523))
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))
    