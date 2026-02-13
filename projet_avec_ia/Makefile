# =============================================================================
# Makefile principal — Projet P41-2026
# Comparaison des complexités et performances de tris
#
# Usage:
#   make all      → Tout compiler, générer les données, exécuter, produire les graphiques
#   make generate → Générer les données uniquement
#   make compile  → Compiler C et Java
#   make run      → Exécuter tous les tris dans les 3 langages
#   make graphs   → Produire les graphiques
#   make hypothesis → Exécuter le test de l'hypothèse
#   make clean    → Nettoyer tous les fichiers générés
# =============================================================================

# --- Configuration ---
PYTHON     = python3
JAVA       = java
JAVAC      = javac
SEED       = 42
REPEATS    = 5

SIZES      = 100 500 1000 5000 10000 50000 100000
DATA_TYPES = random sorted reversed constant
SORT_NAMES = insertion quick merge bubble selection native

# Tailles réduites pour les tris O(n²) qui seraient trop lents sur 50000/100000
SLOW_SORTS   = insertion bubble selection
MAX_SLOW     = 10000

# --- Répertoires ---
DATA_DIR     = data
RESULTS_DIR  = results
GRAPHS_DIR   = graphs
GEN_DIR      = generator
C_DIR        = c
JAVA_DIR     = java
PYTHON_DIR   = python
HYPO_DIR     = hypothesis

# --- Fichiers ---
RESULTS_CSV  = $(RESULTS_DIR)/results.csv
C_BIN        = $(C_DIR)/sort_benchmark

# =============================================================================
# Cibles principales
# =============================================================================

.PHONY: all generate compile run graphs hypothesis clean info

all: compile generate run graphs hypothesis
	@echo ""
	@echo "============================================"
	@echo " Projet terminé avec succès !"
	@echo " Résultats : $(RESULTS_CSV)"
	@echo " Graphiques : $(GRAPHS_DIR)/"
	@echo " Hypothèse : $(HYPO_DIR)/"
	@echo "============================================"

info:
	@echo "Machine de test :"
	@echo "-------------------"
	@uname -a
	@echo ""
	@echo "CPU :"
	@if [ -f /proc/cpuinfo ]; then \
		grep "model name" /proc/cpuinfo | head -1; \
	else \
		sysctl -n machdep.cpu.brand_string 2>/dev/null || echo "inconnu"; \
	fi
	@echo ""
	@echo "RAM :"
	@if [ -f /proc/meminfo ]; then \
		grep "MemTotal" /proc/meminfo; \
	else \
		sysctl -n hw.memsize 2>/dev/null | awk '{print $$1/1024/1024 " Mo"}' || echo "inconnu"; \
	fi

# =============================================================================
# Compilation
# =============================================================================

compile: $(C_BIN) $(JAVA_DIR)/Main.class
	@echo "[OK] Compilation terminée (C + Java)"

$(C_BIN):
	@echo "[COMPILE] C..."
	$(MAKE) -C $(C_DIR)

$(JAVA_DIR)/Main.class:
	@echo "[COMPILE] Java..."
	$(MAKE) -C $(JAVA_DIR)

# =============================================================================
# Génération des données
# =============================================================================

generate:
	@echo "[GENERATE] Génération des données..."
	@mkdir -p $(DATA_DIR)
	@for size in $(SIZES); do \
		for dtype in $(DATA_TYPES); do \
			$(PYTHON) $(GEN_DIR)/generator.py $$size $$dtype $(DATA_DIR)/$${dtype}_$${size}.txt $(SEED); \
		done; \
	done
	@echo "[OK] Données générées dans $(DATA_DIR)/"

# =============================================================================
# Exécution des benchmarks
# =============================================================================

run: compile generate
	@echo "[RUN] Exécution des benchmarks..."
	@mkdir -p $(RESULTS_DIR)
	@echo "langage,tri,taille,temps_ns,memoire_kb" > $(RESULTS_CSV)
	@for rep in $$(seq 1 $(REPEATS)); do \
		echo "--- Répétition $$rep/$(REPEATS) ---"; \
		for size in $(SIZES); do \
			for dtype in $(DATA_TYPES); do \
				datafile=$(DATA_DIR)/$${dtype}_$${size}.txt; \
				for sort in $(SORT_NAMES); do \
					skip=0; \
					for slow in $(SLOW_SORTS); do \
						if [ "$$sort" = "$$slow" ] && [ $$size -gt $(MAX_SLOW) ]; then \
							skip=1; \
						fi; \
					done; \
					if [ $$skip -eq 1 ]; then \
						continue; \
					fi; \
					echo "  [C]      $$sort | $$dtype | n=$$size"; \
					./$(C_BIN) $$datafile $$sort >> $(RESULTS_CSV) 2>/dev/null; \
					echo "  [Java]   $$sort | $$dtype | n=$$size"; \
					cd $(JAVA_DIR) && $(JAVA) Main ../$$datafile $$sort >> ../$(RESULTS_CSV) 2>/dev/null && cd ..; \
					echo "  [Python] $$sort | $$dtype | n=$$size"; \
					$(PYTHON) $(PYTHON_DIR)/main.py $$datafile $$sort >> $(RESULTS_CSV) 2>/dev/null; \
				done; \
			done; \
		done; \
	done
	@echo "[OK] Résultats dans $(RESULTS_CSV)"

# =============================================================================
# Graphiques
# =============================================================================

graphs: $(RESULTS_CSV)
	@echo "[GRAPHS] Génération des graphiques..."
	@mkdir -p $(GRAPHS_DIR)
	$(PYTHON) $(RESULTS_DIR)/generate_graphs.py $(RESULTS_CSV) $(GRAPHS_DIR)
	@echo "[OK] Graphiques dans $(GRAPHS_DIR)/"

# =============================================================================
# Hypothèse
# =============================================================================

hypothesis:
	@echo "[HYPOTHESIS] Test de l'hypothèse..."
	$(PYTHON) $(HYPO_DIR)/hypothesis.py
	@echo "[OK] Résultats hypothèse dans $(HYPO_DIR)/"

# =============================================================================
# Nettoyage
# =============================================================================

clean:
	@echo "[CLEAN] Nettoyage..."
	$(MAKE) -C $(C_DIR) clean
	$(MAKE) -C $(JAVA_DIR) clean
	rm -rf $(DATA_DIR)
	rm -rf $(GRAPHS_DIR)
	rm -f $(RESULTS_CSV)
	rm -f $(HYPO_DIR)/hypothesis_results.csv
	rm -f $(HYPO_DIR)/hypothesis_graph.png
	@echo "[OK] Nettoyage terminé"