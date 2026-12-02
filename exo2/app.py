# Slide 31 : dictionnaires,Slides32-33:liste de dictionnaires
C = [
    {"nom": "compte1", "solde": 1000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 2000}
]
# Slide 40 : fonction avec paramètres et return ,Slide 35:condition ,Le typage (c: dict, somme: float) est vu dans le slide 42
def deposer(c: dict, somme: float):
    if somme > 0:
        c["solde"] = c["solde"] + somme
    return {"compte": c["nom"], "solde": c["solde"]}
# Slide 40 : fonction avec paramètres et return
# Slides 34-35 : opérateurs et conditions
def retirer(c: dict, somme: float):
    if somme > 0 and somme <= c["solde"]:
        c["solde"] = c["solde"] - somme
    else:
        print("Retrait impossible")
    return {"compte": c["nom"], "solde": c["solde"]}
# Slide 38 : boucle for
# Slide 40 : fonction et return
def afficher(c:list):
    total = 0
    for compte in c:
        total = total + compte["solde"]
    return {"total":total}
# Slides 35 et 38 : condition et boucle for
# Slide 27 : append()
# Slide 31 : dictionnaire
def filtre1000(c: list):
    resultat = []
    for compte in c:
        if compte["solde"] >= 1000:
            resultat.append({
                "compte": compte["nom"],
                "solde": compte["solde"]
            })
    return resultat
# Slide 43 : fonction lambda
def trier(c: list):
    triee = sorted(c, key=lambda x: x["solde"], reverse=True)
    resultat = []
    for compte in triee:
        resultat.append({
            "compte": compte["nom"],
            "solde": compte["solde"]
        })
    return resultat
# Slide 55 : point d'entrée du programme
if __name__ == "__main__":
    print(deposer(C[0], 500))
    print(retirer(C[1], 200))
    print(retirer(C[1], 9999999))
    print(deposer(C[2], -523))
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))