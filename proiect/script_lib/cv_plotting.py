import time
from matplotlib.figure import Figure
from script_lib.cv_bkt import ruleaza_nearest_neighbor_tsp
from script_lib.cv_hill import ruleaza_hill_climbing_tsp
from script_lib.cv_annealing import ruleaza_annealing_tsp

def genereaza_grafic_comparatie_tsp(valori_n=None):
    if valori_n is None:
        valori_n = [10, 20, 35, 50, 75] # Include N>50 conform cerinței!
        
    timpi_nn, costuri_nn = [], []
    timpi_hc, costuri_hc = [], []
    timpi_sa, costuri_sa = [], []
    
    for n in valori_n:
        # Benchmark NN
        start = time.perf_counter()
        r_nn = ruleaza_nearest_neighbor_tsp(n)
        timpi_nn.append(time.perf_counter() - start)
        costuri_nn.append(r_nn.get("distanta", 0))
        
        # Benchmark HC
        start = time.perf_counter()
        r_hc = ruleaza_hill_climbing_tsp(n)
        timpi_hc.append(time.perf_counter() - start)
        costuri_hc.append(r_hc.get("distanta", 0))
        
        # Benchmark SA
        start = time.perf_counter()
        r_sa = ruleaza_annealing_tsp(n, temp_initiala=1000, alpha=0.95)
        timpi_sa.append(time.perf_counter() - start)
        costuri_sa.append(r_sa.get("distanta", 0))

    # Creăm o figură cu 2 sub-grafice suprapuse
    fig = Figure(figsize=(6, 5), dpi=100)
    
    # Sub-grafic 1: TIMP DE EXECUȚIE
    ax1 = fig.add_subplot(211)
    ax1.plot(valori_n, timpi_nn, marker='o', color='blue', label='NN')
    ax1.plot(valori_n, timpi_hc, marker='s', color='orange', label='HC')
    ax1.plot(valori_n, timpi_sa, marker='^', color='green', label='SA')
    ax1.set_ylabel("Timp (Secunde)", fontsize=9)
    ax1.set_title("Analiză TSP Completă (N până la 75)", fontsize=11, fontweight='bold')
    ax1.grid(True, linestyle='--', alpha=0.5)
    ax1.legend(fontsize=8)

    # Sub-grafic 2: COST (DISTANȚĂ) -> Îndeplinește cerința de Performanță/Cost
    ax2 = fig.add_subplot(212)
    ax2.plot(valori_n, costuri_nn, marker='o', color='blue', linestyle=':', label='NN (Greedy)')
    ax2.plot(valori_n, costuri_hc, marker='s', color='orange', linestyle='--', label='HC (Euristic)')
    ax2.plot(valori_n, costuri_sa, marker='^', color='green', linestyle='-', label='SA (Meta-euristic)')
    ax2.set_xlabel("Număr de Orașe (N)", fontsize=9)
    ax2.set_ylabel("Cost Traseu (Distanță)", fontsize=9)
    ax2.grid(True, linestyle='--', alpha=0.5)
    ax2.legend(fontsize=8)
    
    fig.tight_layout()
    return fig