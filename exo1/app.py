# Liste de tuple (vu dans le slide 26 + 28)
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]
# Fonction avec paramètre de type float et retour un booléen(vu dans le slide 40 et 41)
def B(note: float) -> bool: 
# opérateur relationnel >= (vu dans le slide 34) 
    return note >= 10     
 # fonction avec paramètre de type list et retour de type list
def A(students: list) -> list:  
    resultats = []  
 # la boucle for pour parcourir la liste (vu dans le slide 38)
    for etu in students:
# accès ou contenue de la liste pour recuperer le matricule et note 1 et 2 (0 = matr 3=note1 4=note2) (vu dans le slide 29)
        mat = etu[0]    
        note1 = etu[3]  
        note2 = etu[4]   
        moyenne = ( note1+note2)/2 # 
 # condition if / else (vu dans le slide 38) et appel de la fonction B (vu dans le slide 40)
        if B(moyenne):
            res = "ADMIS"
        else:
            res = "AJOURNE"
# append() (vu dans le slide 27) pour ajouter dictionnaire a la fin de la liste (slide 31 et 32)
        resultats.append({"mat": mat, "result": res})
    return resultats
# la fonction C qui appelle A (qui appelle B) puis affiche
def C():
    resultats = A(students)
# la boucle for slide 38
    for r in resultats: 
# acces à un dictionnaire par clé dans le slide 31
        print(f"{r['mat']}: {r['result']}")  
# Slide 55 point d'entrée du programme
if __name__ == "__main__":
    print(A(students))
    C()