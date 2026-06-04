import time

def este_sigur(tabla, rand, col, n):
    """
    Verifică dacă o regină poate fi plasată pe tabla[rand][col].
    Această funcție este apelată doar pentru coloanele anterioare (0 .. col-1).
    """
    # Verificăm linia în stânga
    for i in range(col):
        if tabla[rand][i] == 1:
            return False

    # Verificăm diagonala principală în sus (stânga-sus)
    for i, j in zip(range(rand, -1, -1), range(col, -1, -1)):
        if tabla[i][j] == 1:
            return False

    # Verificăm diagonala secundară în jos (stânga-jos)
    for i, j in zip(range(rand, n, 1), range(col, -1, -1)):
        if tabla[i][j] == 1:
            return False

    return True

def rezolva_bkt_util(tabla, col, n, solutii):
    """ Funcție recursivă utilitară pentru determinarea soluțiilor. """
    # Dacă toate reginele sunt plasate, am găsit o soluție
    if col >= n:
        # Salvăm o copie a tablei curente în lista de soluții
        copie_tabla = [rand[:] for rand in tabla]
        solutii.append(copie_tabla)
        return False # Returnăm False pentru a forța BKT să caute și restul soluțiilor

    for i in range(n):
        if este_sigur(tabla, i, col, n):
            tabla[i][col] = 1 # Plasăm regina

            # Recurență pentru plasarea restului reginelor
            rezolva_bkt_util(tabla, col + 1, n, solutii)

            tabla[i][col] = 0 # Backtracking (eliminăm regina)

    return False

def ruleaza_backtracking_regine(n):
    """
    Funcția principală apelată din start.py.
    Primește numărul de regine din GUI și returnează un dicționar cu statistici și soluții.
    """
    # Gestiune de erori pentru a proteja interfața grafică
    try:
        if n < 1:
            return {"succes": False, "eroare": "Numărul de regine trebuie să fie cel puțin 1."}
        
        # Limitare de siguranță pentru modul desktop (BKT peste N=12 poate îngheța thread-ul principal)
        if n > 12:
            return {
                "succes": False, 
                "eroare": "Pentru Backtracking, N > 12 durează prea mult.\nAlegeți o valoare mai mică sau folosiți un algoritm euristic (HC/SA/GA)."
            }

        # Inițializăm tabla cu 0
        tabla = [[0 for _ in range(n)] for _ in range(n)]
        solutii = []

        start_time = time.perf_counter()
        rezolva_bkt_util(tabla, 0, n, solutii)
        end_time = time.perf_counter()

        durata_executie = end_time - start_time

        # Pregătim structura de răspuns
        if len(solutii) > 0:
            return {
                "succes": True,
                "numar_solutii": len(solutii),
                "timp_executie": f"{durata_executie:.6f} secunde",
                "prima_solutie": solutii[0], # Trimitem prima configurație pentru vizualizarea pe canvas
                "mesaj": f"A fost găsit un total de {len(solutii)} soluții în {durata_executie:.4f} secunde."
            }
        else:
            return {
                "succes": True,
                "numar_solutii": 0,
                "timp_executie": f"{durata_executie:.6f} secunde",
                "prima_solutie": None,
                "mesaj": f"Nu există soluții pentru N={n}. Timp calcul: {durata_executie:.4f} secunde."
            }

    except Exception as e:
        return {"succes": False, "eroare": f"Eroare internă în algoritm: {str(e)}"}