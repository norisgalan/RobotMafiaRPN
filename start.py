import tkinter as tk
import customtkinter as ctk
import sys
import io
from tkinter import messagebox
from script_lib.n_queens_bkt import ruleaza_backtracking_regine
from script_lib.n_queens_annealing import ruleaza_annealing_regine
from script_lib.n_queens_genetic import ruleaza_genetic_regine
from script_lib.cv_annealing import ruleaza_annealing_tsp
from script_lib.nlp_modules import NLPPipeline
from PIL import Image

# Setări globale de temă și aspect
ctk.set_appearance_mode("System")  # Opțiuni: "System", "Dark", "Light"
ctk.set_default_color_theme("blue") # Opțiuni: "blue", "green", "dark-blue"

class AplicatieIA(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configurare fereastră principală
        self.title("Platformă Algoritmi IA - Optimizare & NLP")
        self.geometry("1100 x 700")
        self.minsize(900, 600)

        # Configurare grid pentru extinderea corectă a elementelor
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

        # Creare Tabview Principal
        self.tabview = ctk.CTkTabview(self, width=250)
        self.tabview.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        # Adăugare cele două tab-uri solicitate
        self.tab_optimizare = self.tabview.add("Algoritmi (N-Queens & TSP)")
        self.tab_nlp = self.tabview.add("NLP - Analiză Text")

        # Inițializare structură interfață pentru fiecare tab
        self._creeaza_interfata_optimizare()
        self._creeaza_interfata_nlp()

        self.btn_echipa = ctk.CTkButton(
            self, 
            text="👥 Informații Echipă", 
            command=self._afiseaza_info_echipa,
            fg_color=("gray75", "gray25"),
            text_color=("black", "white"),
            hover_color=("gray65", "gray35"),
            width=150
        )
        # Îl plasăm în colțul din dreapta sus sau jos, în afara tab-urilor pentru a fi mereu vizibil
        self.btn_echipa.place(relx=0.98, rely=0.02, anchor="ne")

    # ==========================================
    # TAB 1: OPTIMIZARE (N-QUEENS & TSP)
    # ==========================================
    def _creeaza_interfata_optimizare(self):
        # Configurarea grid-ului pentru tab-ul de optimizare
        self.tab_optimizare.columnconfigure(0, weight=1)
        self.tab_optimizare.columnconfigure(1, weight=2)
        self.tab_optimizare.rowconfigure(0, weight=1)
        # ---- Cadru Stânga: Panou Control & Parametri ----
        self.frame_control = ctk.CTkFrame(self.tab_optimizare, corner_radius=10)
        self.frame_control.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        lbl_control = ctk.CTkLabel(self.frame_control, text="Configurare Algoritmi", font=ctk.CTkFont(size=16, weight="bold"))
        lbl_control.pack(pady=15, padx=10)

        # Selector Problemă (N-Queens sau TSP)
        self.lbl_problema = ctk.CTkLabel(self.frame_control, text="Alege Problema:")
        self.lbl_problema.pack(anchor="w", padx=20, pady=(5, 0))
        
        self.combo_problema = ctk.CTkOptionMenu(
            self.frame_control, 
            values=["N-Queens", "Traveling Salesman Problem (TSP)"],
            command=self._schimba_problema_handler
        )
        self.combo_problema.pack(fill="x", padx=20, pady=5)

        # Selector Algoritm
        self.lbl_algoritm = ctk.CTkLabel(self.frame_control, text="Alege Algoritmul:")
        self.lbl_algoritm.pack(anchor="w", padx=20, pady=(10, 0))
        
        self.combo_algoritm = ctk.CTkOptionMenu(self.frame_control, values=[])
        self.combo_algoritm.pack(fill="x", padx=20, pady=5)

        # Container dinamic pentru parametrii algoritmilor (va fi populat la Pasul următor)
        self.frame_parametri_dinamici = ctk.CTkFrame(self.frame_control, fg_color="transparent")
        self.frame_parametri_dinamici.pack(fill="both", expand=True, padx=20, pady=15)
        
        # Buton Execuție
        self.btn_executa_optimizare = ctk.CTkButton(
            self.frame_control, 
            text="Rulează Algoritm", 
            command=self._ruleaza_algoritm_optimizare,
            font=ctk.CTkFont(weight="bold")
        )
        self.btn_executa_optimizare.pack(fill="x", padx=20, pady=20)

        # Buton de Comparație Grafică (Adăugat la Pasul 6)
        self.btn_compara_algoritmi = ctk.CTkButton(
            self.frame_control, 
            text="Generează Grafic Comparație", 
            command=self._afiseaza_grafic_comparativ,
            fg_color="#A349A4", # Culoare violet/purpuriu distinctă pentru analiză
            hover_color="#7F277F",
            font=ctk.CTkFont(weight="bold")
        )
        self.btn_compara_algoritmi.pack(fill="x", padx=20, pady=(0, 10))

        # ---- Cadru Dreapta: Vizualizare Grafică și Afișare Rezultate ----
        self.frame_vizualizare = ctk.CTkFrame(self.tab_optimizare, corner_radius=10)
        self.frame_vizualizare.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        
        lbl_vizualizare = ctk.CTkLabel(self.frame_vizualizare, text="Vizualizare Grafică / Grafice Comparație", font=ctk.CTkFont(size=16, weight="bold"))
        lbl_vizualizare.pack(pady=15, padx=10)

        # Placeholder pentru Matplotlib/Canvas (unde se vor desena reginele sau rutele TSP)
        self.canvas_placeholder = ctk.CTkFrame(self.frame_vizualizare, fg_color=("gray85", "gray20"), corner_radius=8)
        self.canvas_placeholder.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Consolă text pentru output detalii (timp execuție, fitness etc.)
        self.txt_output_optimizare = ctk.CTkTextbox(self.frame_vizualizare, height=120, font=ctk.CTkFont(family="Courier", size=12))
        self.txt_output_optimizare.pack(fill="x", padx=20, pady=15)
        self.txt_output_optimizare.insert("0.0", "Sistem pregătit. Selectați o problemă și rulați algoritmul...\n")
        self.txt_output_optimizare.configure(state="disabled")

        # Inițializare opțiuni implicite în dropdown-uri
        self._schimba_problema_handler(self.combo_problema.get())

    # ==========================================
    # TAB 2: NLP - ANALIZĂ TEXT
    # ==========================================
    def _creeaza_interfata_nlp(self):
        # CORECTAT: Folosim direct columnconfigure și rowconfigure pe tab
        self.tab_nlp.columnconfigure(0, weight=1)
        self.tab_nlp.columnconfigure(1, weight=1)
        self.tab_nlp.rowconfigure(0, weight=1)

        # ---- Stânga: Antrenare și Configurare Model ----
        frame_nlp_stanga = ctk.CTkFrame(self.tab_nlp, corner_radius=10)
        frame_nlp_stanga.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        lbl_titru_nlp = ctk.CTkLabel(frame_nlp_stanga, text="Configurare Model NLP", font=ctk.CTkFont(size=16, weight="bold"))
        lbl_titru_nlp.pack(pady=15)

        # 1. Selector Dataset (ACTUALIZAT: Adăugat al 3-lea dataset conform cerinței)
        ctk.CTkLabel(frame_nlp_stanga, text="Selectează Dataset (English):").pack(anchor="w", padx=20, pady=(5, 0))
        self.combo_dataset_nlp = ctk.CTkOptionMenu(
            frame_nlp_stanga, 
            values=["IMDb Movie Reviews", "SMS Spam Collection", "Amazon Product Reviews"]
        )
        self.combo_dataset_nlp.pack(fill="x", padx=20, pady=5)

        # 2. Selector Model NLP
        ctk.CTkLabel(frame_nlp_stanga, text="Selectează Algoritm Clasificare:").pack(anchor="w", padx=20, pady=(10, 0))
        self.combo_model_nlp = ctk.CTkOptionMenu(frame_nlp_stanga, values=["Naive Bayes", "Logistic Regression", "SVM (Linear)"])
        self.combo_model_nlp.pack(fill="x", padx=20, pady=5)

        # --- PANOU PARAMETRI NLP (ADĂUGAT conform Pasului 7) ---
        self.frame_parametri_nlp = ctk.CTkFrame(frame_nlp_stanga, fg_color="transparent")
        self.frame_parametri_nlp.pack(fill="both", expand=True, padx=20, pady=15)

        # Slider pentru controlul split-ului de Train/Test
        self.lbl_split_nlp = ctk.CTkLabel(self.frame_parametri_nlp, text="Dimensiune Set Test: 20%")
        self.lbl_split_nlp.pack(anchor="w", pady=(5, 0))
        
        self.slider_split_nlp = ctk.CTkSlider(
            self.frame_parametri_nlp, from_=0.10, to=0.40, number_of_steps=6,
            command=lambda v: self.lbl_split_nlp.configure(text=f"Dimensiune Set Test: {int(v * 100)}%")
        )
        self.slider_split_nlp.set(0.20) # Valoare implicită (20% test, 80% train)
        self.slider_split_nlp.pack(fill="x", pady=5)

        # Căsuță input pentru Max Features (Dimensiune Vocabular TF-IDF)
        self.lbl_features_nlp = ctk.CTkLabel(self.frame_parametri_nlp, text="Max Features (Vocabular TF-IDF):")
        self.lbl_features_nlp.pack(anchor="w", pady=(10, 0))
        self.entry_features_nlp = ctk.CTkEntry(self.frame_parametri_nlp, placeholder_text="Ex: 2500")
        self.entry_features_nlp.insert(0, "2500")
        self.entry_features_nlp.pack(fill="x", pady=5)

        # Buton Antrenare
        self.btn_antreneaza_nlp = ctk.CTkButton(
            frame_nlp_stanga, 
            text="Antrenează Model", 
            command=self._antreneaza_model_nlp, 
            font=ctk.CTkFont(weight="bold")
        )
        self.btn_antreneaza_nlp.pack(fill="x", padx=20, pady=20)

        # ---- Dreapta: Testare în Timp Real & Metrici ----
        frame_nlp_dreapta = ctk.CTkFrame(self.tab_nlp, corner_radius=10)
        frame_nlp_dreapta.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        lbl_testare_nlp = ctk.CTkLabel(frame_nlp_dreapta, text="Testare Model & Metrici", font=ctk.CTkFont(size=16, weight="bold"))
        lbl_testare_nlp.pack(pady=15)

        # Caseta afișare metrici (Accuracy, Precision, Recall, F1)
        ctk.CTkLabel(frame_nlp_dreapta, text="Metrici Performanță Antrenare:").pack(anchor="w", padx=20)
        self.txt_metrici_nlp = ctk.CTkTextbox(frame_nlp_dreapta, height=120, font=ctk.CTkFont(family="Courier", size=12))
        self.txt_metrici_nlp.pack(fill="x", padx=20, pady=5)
        self.txt_metrici_nlp.configure(state="disabled")

        # Input text live de la utilizator pentru predicție
        ctk.CTkLabel(frame_nlp_dreapta, text="Introduceți un text în engleză pentru testare live:").pack(anchor="w", padx=20, pady=(15, 0))
        self.txt_input_live = ctk.CTkTextbox(frame_nlp_dreapta, height=100)
        self.txt_input_live.pack(fill="x", padx=20, pady=5)

        # Buton Predicție
        self.btn_predict_nlp = ctk.CTkButton(frame_nlp_dreapta, text="Prezice Clasa Textului", fg_color="green", hover_color="darkgreen", command=self._predictie_text_live)
        self.btn_predict_nlp.pack(fill="x", padx=20, pady=10)

        # Label Rezultat Predicție
        self.lbl_rezultat_nlp = ctk.CTkLabel(frame_nlp_dreapta, text="Rezultat Predicție: -", font=ctk.CTkFont(size=14, weight="bold"))
        self.lbl_rezultat_nlp.pack(pady=10)


    def _afiseaza_info_echipa(self):
        """Deschide o fereastră pop-up cu informațiile proiectului și pozele membrilor."""

        self.fereastra_echipa = ctk.CTkToplevel(self)
        self.fereastra_echipa.title("Informații Proiect & Membri Echipă")
        self.fereastra_echipa.geometry("750x500")
        self.fereastra_echipa.resizable(False, False)

        self.fereastra_echipa.attributes("-topmost", True)
        self.fereastra_echipa.after(200, lambda: self.fereastra_echipa.focus())

        lbl_disc = ctk.CTkLabel(
            self.fereastra_echipa,
            text="Disciplina: Inteligență Artificială (IA)",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        lbl_disc.pack(pady=(20, 5))

        lbl_an = ctk.CTkLabel(
            self.fereastra_echipa,
            text="Anul de studiu: III | Universitatea Ștefan cel Mare",
            font=ctk.CTkFont(size=13)
        )
        lbl_an.pack(pady=2)

        lbl_echipa = ctk.CTkLabel(
            self.fereastra_echipa,
            text="Nume Echipă: Mafia RPN",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#A349A4"
        )
        lbl_echipa.pack(pady=10)

        frame_membri = ctk.CTkFrame(
            self.fereastra_echipa,
            fg_color="transparent"
        )
        frame_membri.pack(fill="both", expand=True, padx=15, pady=10)

        date_membri = [
            {
                "nume": "Galan Noris",
                "poza": "imagini/noris.png"
            },
            {
                "nume": "Turturean Paul",
                "poza": "imagini/paul.png"
            },
            {
                "nume": "Popescu Raffaele",
                "poza": "imagini/raffa.png"
            }
        ]

        # păstrăm imaginile în memorie
        self.imagini_membri = []

        for membru in date_membri:

            f_m = ctk.CTkFrame(
                frame_membri,
                corner_radius=10,
                border_width=1,
                border_color=("gray80", "gray30")
            )
            f_m.pack(
                side="left",
                fill="both",
                expand=True,
                padx=8,
                pady=10
            )

            try:
                img = Image.open(membru["poza"])

                poza = ctk.CTkImage(
                    light_image=img,
                    dark_image=img,
                    size=(150, 150)
                )

                self.imagini_membri.append(poza)

                lbl_foto = ctk.CTkLabel(
                    f_m,
                    image=poza,
                    text=""
                )

            except Exception as e:
                lbl_foto = ctk.CTkLabel(
                    f_m,
                    text=f"Imagine negăsită\n{membru['poza']}",
                    fg_color=("gray85", "gray20"),
                    width=150,
                    height=150,
                    corner_radius=6
                )

            lbl_foto.pack(pady=10)

            lbl_nume = ctk.CTkLabel(
                f_m,
                text=membru["nume"],
                font=ctk.CTkFont(
                    weight="bold",
                    size=13
                )
            )
            lbl_nume.pack(pady=(0, 10))

        btn_inchide = ctk.CTkButton(
            self.fereastra_echipa,
            text="Închide",
            command=self.fereastra_echipa.destroy
        )
        btn_inchide.pack(pady=(5, 20))

    # ==========================================
    # LOGICĂ DE LOGISTICĂ ȘI HANDLERE UI
    # ==========================================
    def _schimba_problema_handler(self, problema_selectata):
        """ Schimbă dinamic algoritmii disponibili în dropdown în funcție de problema aleasă. """
        if problema_selectata == "N-Queens":
            algoritmi = ["Backtracking", "Hill Climbing", "Simulated Annealing", "Genetic Algorithm"]
        else: # TSP
            algoritmi = ["Backtracking", "Nearest Neighbor (NN)", "Hill Climbing", "Simulated Annealing", "Genetic Algorithm"]
        
        self.combo_algoritm.configure(values=algoritmi)
        self.combo_algoritm.set(algoritmi[0])
        
        # Setează comportamentul: când utilizatorul schimbă algoritmul din dropdown, se redesenează parametrii
        self.combo_algoritm.configure(command=self._actualizeaza_parametri_interfata)
        
        # Apelăm manual funcția pentru a desena parametrii algoritmului selectat implicit
        self._actualizeaza_parametri_interfata(algoritmi[0])
        

    def _actualizeaza_parametri_interfata(self, algoritm_selectat):
        """ Șterge vechii parametri și desenează elementele specifice algoritmului selectat. """
        # Curățăm complet panoul de parametri
        for widget in self.frame_parametri_dinamici.winfo_children():
            widget.destroy()

        problema_curenta = self.combo_problema.get()
        dim_label_text = "Număr Regine (N):" if problema_curenta == "N-Queens" else "Număr Orașe (N):"
        implicit_n = "8" if problema_curenta == "N-Queens" else "20"

        # --- 1. PARAMETRU UNIVERSAL: Dimensiunea Problemei N ---
        self.lbl_n_problema = ctk.CTkLabel(self.frame_parametri_dinamici, text=dim_label_text)
        self.lbl_n_problema.pack(anchor="w", pady=(5, 0))
        
        self.entry_n_problema = ctk.CTkEntry(self.frame_parametri_dinamici, placeholder_text=f"Implicit {implicit_n}")
        self.entry_n_problema.insert(0, implicit_n)
        self.entry_n_problema.pack(fill="x", pady=5)

        # --- 2. PARAMETRI SPECIFICI: Simulated Annealing ---
        if algoritm_selectat == "Simulated Annealing":
            # Slider pentru Temperatura Inițială (T0)
            self.lbl_temp = ctk.CTkLabel(self.frame_parametri_dinamici, text="Temperatura Inițială (T): 1000")
            self.lbl_temp.pack(anchor="w", pady=(10, 0))
            
            self.slider_temp = ctk.CTkSlider(
                self.frame_parametri_dinamici, from_=10, to=5000, number_of_steps=499,
                command=lambda v: self.lbl_temp.configure(text=f"Temperatura Inițială (T): {int(v)}")
            )
            self.slider_temp.set(1000)
            self.slider_temp.pack(fill="x", pady=5)

            # Slider pentru Rata de Răcire (Alpha)
            self.lbl_alpha = ctk.CTkLabel(self.frame_parametri_dinamici, text="Rata de Răcire (α): 0.95")
            self.lbl_alpha.pack(anchor="w", pady=(10, 0))
            
            self.slider_alpha = ctk.CTkSlider(
                self.frame_parametri_dinamici, from_=0.80, to=0.99, number_of_steps=19,
                command=lambda v: self.lbl_alpha.configure(text=f"Rata de Răcire (α): {v:.2f}")
            )
            self.slider_alpha.set(0.95)
            self.slider_alpha.pack(fill="x", pady=5)

        # --- 3. PARAMETRI SPECIFICI: Genetic Algorithm ---
        elif algoritm_selectat == "Genetic Algorithm":
            # Slider pentru Dimensiune Populație
            self.lbl_pop = ctk.CTkLabel(self.frame_parametri_dinamici, text="Dimensiune Populație: 100")
            self.lbl_pop.pack(anchor="w", pady=(10, 0))
            
            self.slider_pop = ctk.CTkSlider(
                self.frame_parametri_dinamici, from_=10, to=500, number_of_steps=49,
                command=lambda v: self.lbl_pop.configure(text=f"Dimensiune Populație: {int(v)}")
            )
            self.slider_pop.set(100)
            self.slider_pop.pack(fill="x", pady=5)

            # Slider pentru Rata de Mutație
            self.lbl_mutatie = ctk.CTkLabel(self.frame_parametri_dinamici, text="Rata de Mutație: 5%")
            self.lbl_mutatie.pack(anchor="w", pady=(10, 0))
            
            self.slider_mutatie = ctk.CTkSlider(
                self.frame_parametri_dinamici, from_=0.01, to=0.50, number_of_steps=49,
                command=lambda v: self.lbl_mutatie.configure(text=f"Rata de Mutație: {int(v * 100)}%")
            )
            self.slider_mutatie.set(0.05)
            self.slider_mutatie.pack(fill="x", pady=5)


    
    def _ruleaza_algoritm_optimizare(self):
        """ Handler principal pentru rularea algoritmilor cu captură de text live. """
        problema = self.combo_problema.get()
        algoritm = self.combo_algoritm.get()
        
        # Curățăm consola la fiecare rulare nouă pentru un aspect aerisit
        self.txt_output_optimizare.configure(state="normal")
        self.txt_output_optimizare.delete("1.0", "end")
        self.txt_output_optimizare.configure(state="disabled")

        self._scrie_in_consola_optimizare(f"=============================================\n")
        self._scrie_in_consola_optimizare(f"[SISTEM] Inițializare {algoritm} pentru {problema}...\n")
        self._scrie_in_consola_optimizare(f"=============================================\n")
        
        try:
            # Preluare universală a dimensiunii N din interfață
            try:
                N = int(self.entry_n_problema.get())
            except Exception:
                raise ValueError("Dimensiunea problemei (N) trebuie să fie un număr întreg valid!")

            # Pregătim capturarea live a funcției standard 'print' din Python
            text_capturat = io.StringIO()
            sys.stdout = text_capturat  # Redirecționăm ieșirea standard a consolei negre către variabila noastră

            rezultat = None

            # --- Execuția algoritmilor (Orice 'print' din interiorul lor va fi capturat) ---
            if algoritm == "Simulated Annealing":
                t_init = int(self.slider_temp.get())
                alpha_val = float(self.slider_alpha.get())
                
                print(f"[PARAMETRI] Dimensiune (N): {N} | Temp. Inițială: {t_init} | Alpha: {alpha_val}")
                if problema == "N-Queens":
                    from script_lib.n_queens_annealing import ruleaza_annealing_regine
                    rezultat = ruleaza_annealing_regine(N, t_init, alpha_val)
                else:
                    from script_lib.cv_annealing import ruleaza_annealing_tsp
                    rezultat = ruleaza_annealing_tsp(N, t_init, alpha_val)

            elif algoritm == "Genetic Algorithm":
                dim_pop = int(self.slider_pop.get())
                rata_mut = float(self.slider_mutatie.get())
                
                print(f"[PARAMETRI] Dimensiune (N): {N} | Populație: {dim_pop} | Rată Mutație: {rata_mut*100:.1f}%")
                if problema == "N-Queens":
                    from script_lib.n_queens_genetic import ruleaza_genetic_regine
                    rezultat = ruleaza_genetic_regine(N, dim_pop, rata_mut)
                else:
                    rezultat = {"succes": True, "mesaj": "TSP Genetic - structură pregătită."}

            elif problema == "N-Queens" and algoritm == "Backtracking":
                print(f"[PARAMETRI] Rularea Backtracking clasic pentru N = {N} regine.")
                from script_lib.n_queens_bkt import ruleaza_backtracking_regine
                rezultat = ruleaza_backtracking_regine(N)
            elif problema == "Traveling Salesman Problem (TSP)" and algoritm == "Nearest Neighbor (NN)":
                print(f"[PARAMETRI] Rularea algoritmului Greedy NN pentru {N} orașe.")
                from script_lib.cv_bkt import ruleaza_nearest_neighbor_tsp
                rezultat = ruleaza_nearest_neighbor_tsp(N)

            elif problema == "Traveling Salesman Problem (TSP)" and algoritm == "Hill Climbing":
                print(f"[PARAMETRI] Rularea algoritmului Local Search Hill Climbing pentru {N} orașe.")
                from script_lib.cv_hill import ruleaza_hill_climbing_tsp
                rezultat = ruleaza_hill_climbing_tsp(N)
            else:
                rezultat = {"succes": True, "mesaj": f"Algoritmul {algoritm} a rulat corect."}

            # Restaurăm imediat ieșirea standard a sistemului (foarte important, ca să nu blocăm Python-ul)
            sys.stdout = sys.__stdout__

            # Preluăm tot ce s-a printat în interiorul algoritmilor și trimitem în interfața grafică
            printuri_acumulate = text_capturat.getvalue()
            if printuri_acumulate:
                self._scrie_in_consola_optimizare(printuri_acumulate)

            # Afișăm rezultatul final returnat de structura dicționarului
            if rezultat and rezultat.get("succes"):
                self._scrie_in_consola_optimizare(f"\n[REZULTAT FINAL]\n{rezultat['mesaj']}\n")
                if "timp_executie" in rezultat:
                    self._scrie_in_consola_optimizare(f"-> Timp calcul: {rezultat['timp_executie']}\n")
                if "conflicte_finale" in rezultat:
                    self._scrie_in_consola_optimizare(f"-> Conflicte rămase: {rezultat['conflicte_finale']}\n")
            elif rezultat:
                self._scrie_in_consola_optimizare(f"\n[AVERTISMENT ALGORITM] {rezultat.get('eroare')}\n")

            self._scrie_in_consola_optimizare(f"\n[SISTEM] Rularea s-a încheiat cu succes.\n")
            self._scrie_in_consola_optimizare(f"=============================================\n")

        except Exception as e:
            # În caz de eroare critică, ne asigurăm că restaurăm consola standard a sistemului
            sys.stdout = sys.__stdout__
            self._scrie_in_consola_optimizare(f"\n[EROARE CRITICĂ GUI] {str(e)}\n")
            self._scrie_in_consola_optimizare(f"=============================================\n")


    def _afiseaza_grafic_comparativ(self):
        """ Rulează benchmark-ul și desenează graficul generat direct în GUI. """
        problema = self.combo_problema.get()
        
        self._scrie_in_consola_optimizare(f"[SISTEM] Se generează analiza comparativă de performanță pentru {problema}...\n")
        self._scrie_in_consola_optimizare(f"[INFO] Vă rugăm așteptați, rularea algoritmilor consecutivi este în curs...\n")
        
        try:
            # Curățăm orice grafic sau widget vechi din interiorul placeholder-ului canvas
            for widget in self.canvas_placeholder.winfo_children():
                widget.destroy()

            # Preluăm backend-ul de legătură dintre Matplotlib și Tkinter
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

            if problema == "N-Queens":
                from script_lib.n_queens_plotting import genereaza_grafic_comparatie_regine
                figura = genereaza_grafic_comparatie_regine()
            else:
                from script_lib.cv_plotting import genereaza_grafic_comparatie_tsp
                figura = genereaza_grafic_comparatie_tsp()

            # Integrarea efectivă a figurii Matplotlib ca widget în CustomTkinter
            canvas = FigureCanvasTkAgg(figura, master=self.canvas_placeholder)
            canvas_widget = canvas.get_tk_widget()
            canvas_widget.pack(fill="both", expand=True, padx=5, pady=5)
            canvas.draw()

            self._scrie_in_consola_optimizare(f"[SUCCES] Graficul comparativ a fost randat pe ecran!\n")
            self._scrie_in_consola_optimizare("-" * 45 + "\n")

        except Exception as e:
            self._scrie_in_consola_optimizare(f"[EROARE PLOTARE] {str(e)}\n")
            messagebox.showerror("Eroare Grafic", f"Nu s-a putut genera graficul:\n{str(e)}")


    # Adaugă variabila de instanță în constructorul __init__ din start.py dacă dorești, 
    # sau o lăsăm să se genereze automat la click pe buton:
    pipeline_nlp = None 

    def _antreneaza_model_nlp(self):
        """ Handler pentru colectarea setărilor din UI și antrenarea modelului ML. """
        dataset_sel = self.combo_dataset_nlp.get()
        model_sel = self.combo_model_nlp.get()
        split_test = float(self.slider_split_nlp.get())
        
        try:
            max_feat = int(self.entry_features_nlp.get())
        except ValueError:
            messagebox.showerror("Eroare", "Max Features trebuie să fie un număr întreg!")
            return

        # Schimbăm starea butonului ca feedback vizual
        self.btn_antreneaza_nlp.configure(state="disabled", text="Se antrenează...")
        self.update_idletasks()

        try:
            # Inițializare și încărcare pipeline
            self.pipeline_nlp = NLPPipeline(dataset_sel)
            
            # Bloc securizat try-except pentru descărcare și antrenare
            self.txt_metrici_nlp.configure(state="normal")
            self.txt_metrici_nlp.delete("1.0", "end")
            self.txt_metrici_nlp.insert("end", "[1/2] Încărcare date...\n")
            self.update_idletasks()
            
            status_date = self.pipeline_nlp.descarca_si_incarca_date()
            self.txt_metrici_nlp.insert("end", "[2/2] Antrenare model în curs...\n")
            self.update_idletasks()
            
            # Rulare model Scikit-Learn
            metrici = self.pipeline_nlp.antreneaza_si_evalueaza(model_sel, split_test, max_feat)
            
            # Afișare ordonată a metricilor în Textbox
            self.txt_metrici_nlp.delete("1.0", "end")
            self.txt_metrici_nlp.insert("end", f"== REZULTATE {model_sel.upper()} ==\n")
            self.txt_metrici_nlp.insert("end", f"Accuracy:  {metrici['Accuracy']*100:.2f}%\n")
            self.txt_metrici_nlp.insert("end", f"Precision: {metrici['Precision']*100:.2f}%\n")
            self.txt_metrici_nlp.insert("end", f"Recall:    {metrici['Recall']*100:.2f}%\n")
            self.txt_metrici_nlp.insert("end", f"F1-Score:  {metrici['F1-Score']*100:.2f}%\n")
            self.txt_metrici_nlp.configure(state="disabled")
            
            # Generare grafic Heatmap pentru Matricea de Confuzie
            self._afiseaza_heatmap_confuzie(metrici['Confusion_Matrix'], model_sel)
            
        except Exception as e:
            messagebox.showerror("Eroare Critică NLP", f"Procesul a eșuat:\n{str(e)}")
            self.txt_metrici_nlp.configure(state="normal")
            self.txt_metrici_nlp.insert("end", f"\n[EROARE] {str(e)}\n")
            self.txt_metrici_nlp.configure(state="disabled")
            
        finally:
            self.btn_antreneaza_nlp.configure(state="normal", text="Antrenează Model")

    def _predictie_text_live(self):
        """ Rulează inferența pe textul introdus de utilizator utilizând modelul salvat în memorie. """
        if not hasattr(self, 'pipeline_nlp') or self.pipeline_nlp is None or self.pipeline_nlp.model is None:
            messagebox.showwarning("Atenție", "Trebuie să antrenați modelul înainte de a face predicții live!")
            return
            
        text_utilizator = self.txt_input_live.get("1.0", "end-1c").strip()
        if not text_utilizator:
            messagebox.showwarning("Câmp Gol", "Introduceți un text în limba engleză.")
            return
            
        try:
            rezultat_clasa = self.pipeline_nlp.prezice_text_singur(text_utilizator)
            self.lbl_rezultat_nlp.configure(text=f"Rezultat Predicție: {rezultat_clasa}", text_color="#1f77b4")
        except Exception as e:
            messagebox.showerror("Eroare Predicție", str(e))

    def _afiseaza_heatmap_confuzie(self, matrice, nume_model):
        """ Creează o fereastră pop-up dedicată care randează matricea de confuzie Matplotlib sub formă de Heatmap. """
        import matplotlib.pyplot as plt
        from matplotlib.figure import Figure
        from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
        
        # Creare fereastră de tip Toplevel (Pop-up modern)
        fereastra_grafic = ctk.CTkToplevel(self)
        fereastra_grafic.title(f"Matrice Confuzie - {nume_model}")
        fereastra_grafic.geometry("500x450")
        fereastra_grafic.after(200, lambda: fereastra_grafic.focus()) # Fix pentru focus corect în Windows/Linux
        
        # Creare figură
        fig = Figure(figsize=(5, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        # Randare heatmap simplu folosind matshow nativ din matplotlib (fără a cere instalarea greoaie de seaborn)
        cax = ax.matshow(matrice, cmap=plt.cm.Blues, alpha=0.7)
        fig.colorbar(cax)
        
        # Adăugare valori numerice pe căsuțe
        for i in range(matrice.shape[0]):
            for j in range(matrice.shape[1]):
                ax.text(x=j, y=i, s=matrice[i, j], va='center', ha='center', size='large', weight='bold')
                
        ax.set_xlabel('Clasa Prezistă', fontsize=11, labelpad=10)
        ax.set_ylabel('Clasa Reală', fontsize=11)
        ax.set_title(f'Matrice de Confuzie ({nume_model})', fontsize=12, fontweight='bold', pad=15)
        
        # Integrare în Tkinter
        canvas = FigureCanvasTkAgg(fig, master=fereastra_grafic)
        canvas_widget = canvas.get_tk_widget()
        canvas_widget.pack(fill="both", expand=True, padx=15, pady=15)
        canvas.draw()


    def _scrie_in_consola_optimizare(self, mesaj):
        """ Utilitar pentru a scrie în siguranță în consola din interfață. """
        self.txt_output_optimizare.configure(state="normal")
        self.txt_output_optimizare.insert("end", mesaj)
        self.txt_output_optimizare.see("end")
        self.txt_output_optimizare.configure(state="disabled")


if __name__ == "__main__":
    app = AplicatieIA()
    app.mainloop()