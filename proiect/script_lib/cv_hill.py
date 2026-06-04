import random
import math

def calculeaza_lungime_traseu(traseu, orase):
    dist = 0
    for i in range(len(traseu) - 1):
        p1, p2 = orase[traseu[i]], orase[traseu[i+1]]
        dist += math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
    # Închidem bucla
    p1, p2 = orase[traseu[-1]], orase[traseu[0]]
    dist += math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
    return dist

def ruleaza_hill_climbing_tsp(n_orase, max_iteratii=1000):
    """ Algoritmul Hill Climbing (Stochastic 2-opt) pentru TSP. """
    try:
        random.seed(42)
        orase = {i: (random.randint(10, 100), random.randint(10, 100)) for i in range(n_orase)}
        
        # Generăm o stare inițială aleatorie
        traseu_curent = list(range(n_orase))
        random.shuffle(traseu_curent)
        distanta_curenta = calculeaza_lungime_traseu(traseu_curent, orase)
        
        imbunatatit = True
        iteratie = 0
        
        while imbunatatit and iteratie < max_iteratii:
            imbunatatit = False
            iteratie += 1
            
            # Încercăm mutări din vecinătate (inversăm două indexuri)
            for i in range(1, n_orase - 1):
                for j in range(i + 1, n_orase):
                    nou_traseu = traseu_curent[:]
                    # Inversăm secvența dintre i și j (optimizare 2-opt)
                    nou_traseu[i:j] = reversed(nou_traseu[i:j])
                    
                    noua_distanta = calculeaza_lungime_traseu(nou_traseu, orase)
                    
                    if noua_distanta < distanta_curenta:
                        traseu_curent = nou_traseu
                        distanta_curenta = noua_distanta
                        imbunatatit = True
                        break
                if imbunatatit:
                    break
                    
        return {
            "succes": True,
            "mesaj": f"Hill Climbing optimizat în {iteratie} iterații.\n"
                     f"-> Distanța minimă locală găsită: {distanta_curenta:.2f} unități.\n"
                     f"-> Traseul determinat: {traseu_curent[:10]}...",
            "distanta": distanta_curenta
        }
    except Exception as e:
        return {"succes": False, "eroare": str(e)}