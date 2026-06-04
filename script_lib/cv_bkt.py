import math
import random

def calculeaza_distanta_euclidiana(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def ruleaza_nearest_neighbor_tsp(n_orase):
    """
    Algoritmul Nearest Neighbor pentru TSP.
    Pornește dintr-un oraș aleator și alege mereu cel mai apropiat vecin nevizitat.
    """
    try:
        # 1. Generăm coordonate aleatorii pentru orașe (simulare dataset dinamic)
        random.seed(42)  # Seed fix pentru consistență la teste
        orase = {i: (random.randint(10, 100), random.randint(10, 100)) for i in range(n_orase)}
        
        oras_start = 0
        nevizitate = list(range(1, n_orase))
        traseu = [oras_start]
        distanta_totala = 0
        
        oras_curent = oras_start
        
        # 2. Bucla Greedy NN
        while nevizitate:
            urmatorul_oras = min(nevizitate, key=lambda x: calculeaza_distanta_euclidiana(orase[oras_curent], orase[x]))
            distanta_totala += calculeaza_distanta_euclidiana(orase[oras_curent], orase[urmatorul_oras])
            traseu.append(urmatorul_oras)
            nevizitate.remove(urmatorul_oras)
            oras_curent = urmatorul_oras
            
        # Închidem bucla înapoi la orașul de start
        distanta_totala += calculeaza_distanta_euclidiana(orase[oras_curent], orase[oras_start])
        traseu.append(oras_start)
        
        return {
            "succes": True,
            "mesaj": f"Nearest Neighbor finalizat cu succes pentru {n_orase} orașe.\n"
                     f"-> Distanța totală a traseului: {distanta_totala:.2f} unități.\n"
                     f"-> Traseul determinat: {traseu[:10]}... (extras primele 10)",
            "distanta": distanta_totala
        }
    except Exception as e:
        return {"succes": False, "eroare": str(e)}