import time
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from script_lib.n_queens_bkt import ruleaza_backtracking_regine
from script_lib.n_queens_annealing import ruleaza_annealing_regine

def genereaza_grafic_comparatie_regine(valori_n=None):
    """
    Rulează algoritmii pentru dimensiuni diferite ale lui N și returnează
    un obiect Figure Matplotlib cu analiza timpilor de execuție.
    """
    if valori_n is None:
        valori_n = [4, 5, 6, 7, 8, 9, 10, 11] # Valori sigure pentru BKT ca să nu înghețe execuția
        
    timpi_bkt = []
    timpi_sa = []
    n_efectiv_bkt = [] # Separăm BKT în caz că se oprește la valori mari
    
    for n in valori_n:
        # 1. Benchmark Backtracking
        if n <= 11: # Protecție adițională de timp
            start = time.perf_counter()
            ruleaza_backtracking_regine(n)
            durata = time.perf_counter() - start
            timpi_bkt.append(durata)
            n_efectiv_bkt.append(n)
            
        # 2. Benchmark Simulated Annealing (folosind parametri standard: T=1000, alpha=0.95)
        start = time.perf_counter()
        ruleaza_annealing_regine(n, temp_initiala=1000, alpha=0.95)
        durata = time.perf_counter() - start
        timpi_sa.append(durata)

    # Creare figură Matplotlib adaptată pentru interfețe întunecate/luminoase
    fig = Figure(figsize=(6, 4), dpi=100)
    ax = fig.add_subplot(111)
    
    # Desenare linii de comparație
    ax.plot(n_efectiv_bkt, timpi_bkt, marker='o', color='#1f77b4', linewidth=2, label='Backtracking (BKT)')
    ax.plot(valori_n, timpi_sa, marker='s', color='#ff7f0e', linewidth=2, label='Simulated Annealing (SA)')
    
    ax.set_title("Comparație Timp de Execuție: BKT vs SA", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Dimensiunea Problemei (N Regine)", fontsize=10)
    ax.set_ylabel("Timp Execuție (Secunde)", fontsize=10)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.legend(loc="upper left")
    
    # Ajustare automată a marginilor
    fig.tight_layout()
    return fig