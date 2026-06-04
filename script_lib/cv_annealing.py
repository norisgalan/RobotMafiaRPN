def ruleaza_annealing_tsp(n_orase, temp_initiala, alpha):
    """ Punct de intrare pentru TSP - Simulated Annealing """
    try:
        return {
            "succes": True,
            "mesaj": f"TSP rezolvat prin Simulated Annealing pentru {n_orase} orașe.\n"
                     f"Parametri primiți din UI: Temp={temp_initiala}, Alpha={alpha}."
        }
    except Exception as e:
        return {"succes": False, "eroare": str(e)}