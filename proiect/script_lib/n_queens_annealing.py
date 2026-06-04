import random
import math

def ruleaza_annealing_regine(n, temp_initiala, alpha):
    """ Implementare Simulated Annealing pentru N-Queens controlată din GUI """
    try:
        # Reprezentare euristică: o listă de lungime N unde starea[i] = rândul reginei de pe coloana i
        stare_curenta = list(range(n))
        random.shuffle(stare_curenta)
        
        T = temp_initiala
        iteratii = 0
        
        # Funcție simplă de calcul al conflictelor (Fitness)
        def calculeaza_conflicte(stare):
            conflicte = 0
            for i in range(len(stare)):
                for j in range(i + 1, len(stare)):
                    if stare[i] == stare[j] or abs(stare[i] - stare[j]) == abs(i - j):
                        conflicte += 1
            return conflicte

        conflicte_curente = calculeaza_conflicte(stare_curenta)

        while T > 0.01 and conflicte_curente > 0:
            iteratii += 1
            # Generăm un vecin prin inversarea pozițiilor a două regine
            noua_stare = stare_curenta[:]
            idx1, idx2 = random.sample(range(n), 2)
            noua_stare[idx1], noua_stare[idx2] = noua_stare[idx2], noua_stare[idx1]
            
            noi_conflicte = calculeaza_conflicte(noua_stare)
            delta = noi_conflicte - conflicte_curente
            
            # Criteriul Metropolis
            if delta < 0 or random.random() < math.exp(-delta / T):
                stare_curenta = noua_stare
                conflicte_curente = noi_conflicte
                
            T *= alpha # Răcire geometrică

        return {
            "succes": True,
            "mesaj": f"Simulated Annealing oprit după {iteratii} iterații la temperatura T={T:.2f}.",
            "conflicte_finale": conflicte_curente,
            "stare": stare_curenta
        }
    except Exception as e:
        return {"succes": False, "eroare": str(e)}