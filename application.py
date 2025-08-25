"""
PROGRAMMATION LINÉAIRE ET PROBLÈMES DE GRAPHES
=============================================

Ce module implémente les modèles de PL pour les problèmes de graphes :
1. Coloration de graphe (PLNE)
2. Plus court chemin (PL)
3. Flot maximal (PL)

Auteur: Basé sur le cours Master I
"""

import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from scipy.optimize import linprog
import pulp
from itertools import product

print("=" * 70)
print("PROGRAMMATION LINÉAIRE ET PROBLÈMES DE GRAPHES")
print("=" * 70)

# ============================================================================
# 1. COLORATION DE GRAPHE - MODÈLE PLNE
# ============================================================================

class ColorationPLNE:
    """
    Modèle PLNE pour la coloration de graphe
    
    Variables:
    - x_{v,c} = 1 si sommet v a couleur c, 0 sinon
    - y_c = 1 si couleur c est utilisée, 0 sinon
    
    Objectif: min Σ y_c (minimiser le nombre de couleurs)
    
    Contraintes:
    - Σ x_{v,c} = 1 pour tout v (chaque sommet a exactement une couleur)
    - x_{u,c} + x_{v,c} ≤ y_c pour tout (u,v) ∈ E, ∀c (éviter conflits)
    - x_{v,c} ≤ y_c pour tout v,c (activer y_c si utilisée)
    """
    
    def __init__(self, graphe, k_max=None):
        self.G = graphe
        self.sommets = list(graphe.nodes())
        self.aretes = list(graphe.edges())
        self.n = len(self.sommets)
        self.k_max = k_max or self.n  # Nombre max de couleurs
        
        print(f"\n🎨 COLORATION DE GRAPHE - MODÈLE PLNE")
        print(f"Graphe: {self.n} sommets, {len(self.aretes)} arêtes")
        print(f"Nombre max de couleurs considérées: {self.k_max}")
    
    def resoudre_avec_pulp(self):
        """Résolution avec PuLP (solveur PLNE)"""
        print(f"\n📊 Résolution avec PuLP...")
        
        # Création du problème
        prob = pulp.LpProblem("Coloration_Graphe", pulp.LpMinimize)
        
        # Variables x_{v,c} et y_c
        x = {}
        y = {}
        
        for v in self.sommets:
            for c in range(1, self.k_max + 1):
                x[v, c] = pulp.LpVariable(f"x_{v}_{c}", cat='Binary')
        
        for c in range(1, self.k_max + 1):
            y[c] = pulp.LpVariable(f"y_{c}", cat='Binary')
        
        # Fonction objectif: minimiser le nombre de couleurs utilisées
        prob += pulp.lpSum([y[c] for c in range(1, self.k_max + 1)])
        
        # Contraintes
        # 1. Chaque sommet a exactement une couleur
        for v in self.sommets:
            prob += pulp.lpSum([x[v, c] for c in range(1, self.k_max + 1)]) == 1
        
        # 2. Éviter les conflits (sommets adjacents avec même couleur)
        for u, v in self.aretes:
            for c in range(1, self.k_max + 1):
                prob += x[u, c] + x[v, c] <= y[c]
        
        # 3. Activer y_c si couleur c est utilisée
        for v in self.sommets:
            for c in range(1, self.k_max + 1):
                prob += x[v, c] <= y[c]
        
        # Résolution
        prob.solve(pulp.PULP_CBC_CMD(msg=0))
        
        if prob.status == pulp.LpStatusOptimal:
            # Extraction de la solution
            coloration = {}
            couleurs_utilisees = []
            
            for v in self.sommets:
                for c in range(1, self.k_max + 1):
                    if x[v, c].value() == 1:
                        coloration[v] = c
                        break
            
            for c in range(1, self.k_max + 1):
                if y[c].value() == 1:
                    couleurs_utilisees.append(c)
            
            nombre_chromatique = len(couleurs_utilisees)
            
            print(f"✅ Solution optimale trouvée!")
            print(f"Nombre chromatique: {nombre_chromatique}")
            print(f"Coloration: {coloration}")
            
            return coloration, nombre_chromatique
        else:
            print("❌ Pas de solution trouvée")
            return None, None
    
    def visualiser_solution(self, coloration):
        """Visualise la solution de coloration"""
        if not coloration:
            return
        
        plt.figure(figsize=(10, 8))
        pos = nx.circular_layout(self.G)
        
        # Couleurs pour la visualisation
        couleurs_plot = ['red', 'blue', 'green', 'orange', 'purple', 'brown', 'pink']
        node_colors = [couleurs_plot[coloration[node] - 1] for node in self.G.nodes()]
        
        nx.draw(self.G, pos,
                node_color=node_colors,
                with_labels=True,
                node_size=1500,
                font_size=12,
                font_weight='bold',
                edge_color='gray',
                width=2)
        
        plt.title("Coloration Optimale du Graphe (PLNE)\n" + 
                 f"Nombre chromatique = {max(coloration.values())}", 
                 fontsize=14, fontweight='bold')
        plt.axis('off')
        plt.tight_layout()
        plt.show()

# ============================================================================
# 2. PLUS COURT CHEMIN - MODÈLE PL
# ============================================================================

class PlusCourtCheminPL:
    """
    Modèle PL pour le plus court chemin
    
    Variables:
    - x_{uv} = 1 si arc (u,v) est dans le chemin, 0 sinon
    
    Objectif: min Σ c_{uv} * x_{uv} (minimiser le coût total)
    
    Contraintes:
    - Σ x_{sv} - Σ x_{us} = 1 (source)
    - Σ x_{ut} - Σ x_{tv} = 1 (puits)  
    - Σ x_{uv} = Σ x_{vw} pour v ∉ {s,t} (conservation)
    """
    
    def __init__(self, graphe, source, puits):
        self.G = graphe
        self.source = source
        self.puits = puits
        self.sommets = list(graphe.nodes())
        self.arcs = list(graphe.edges(data=True))
        
        print(f"\n🗺️ PLUS COURT CHEMIN - MODÈLE PL")
        print(f"Source: {source}, Puits: {puits}")
        print(f"Graphe: {len(self.sommets)} sommets, {len(self.arcs)} arcs")
    
    def resoudre_avec_pulp(self):
        """Résolution avec PuLP"""
        print(f"\n📊 Résolution avec PuLP...")
        
        # Création du problème
        prob = pulp.LpProblem("Plus_Court_Chemin", pulp.LpMinimize)
        
        # Variables x_{uv}
        x = {}
        for u, v, data in self.arcs:
            x[u, v] = pulp.LpVariable(f"x_{u}_{v}", cat='Binary')
        
        # Fonction objectif: minimiser le coût total
        prob += pulp.lpSum([data['weight'] * x[u, v] for u, v, data in self.arcs])
        
        # Contraintes de conservation du flot
        for sommet in self.sommets:
            # Flot sortant - flot entrant
            flot_sortant = pulp.lpSum([x[u, v] for u, v, _ in self.arcs if u == sommet])
            flot_entrant = pulp.lpSum([x[u, v] for u, v, _ in self.arcs if v == sommet])
            
            if sommet == self.source:
                prob += flot_sortant - flot_entrant == 1  # Source
            elif sommet == self.puits:
                prob += flot_sortant - flot_entrant == -1  # Puits
            else:
                prob += flot_sortant - flot_entrant == 0  # Conservation
        
        # Résolution
        prob.solve(pulp.PULP_CBC_CMD(msg=0))
        
        if prob.status == pulp.LpStatusOptimal:
            # Reconstruction du chemin
            arcs_solution = []
            cout_total = 0
            
            for u, v, data in self.arcs:
                if x[u, v].value() == 1:
                    arcs_solution.append((u, v))
                    cout_total += data['weight']
            
            # Reconstruction du chemin ordonné
            chemin = self._reconstruire_chemin(arcs_solution)
            
            print(f"✅ Chemin optimal trouvé!")
            print(f"Chemin: {' → '.join(chemin)}")
            print(f"Coût total: {cout_total}")
            
            return chemin, cout_total, arcs_solution
        else:
            print("❌ Pas de solution trouvée")
            return None, None, None
    
    def _reconstruire_chemin(self, arcs_solution):
        """Reconstruit le chemin à partir des arcs sélectionnés"""
        chemin = [self.source]
        courant = self.source
        
        while courant != self.puits:
            for u, v in arcs_solution:
                if u == courant:
                    chemin.append(v)
                    courant = v
                    break
        
        return chemin
    
    def visualiser_solution(self, chemin, arcs_solution):
        """Visualise la solution du plus court chemin"""
        if not chemin:
            return
        
        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(self.G, seed=42)
        
        # Dessin du graphe de base
        nx.draw_networkx_nodes(self.G, pos, node_color='lightblue', node_size=1000)
        nx.draw_networkx_labels(self.G, pos, font_size=12, font_weight='bold')
        
        # Arcs normaux
        arcs_normaux = [(u, v) for u, v, _ in self.arcs if (u, v) not in arcs_solution]
        nx.draw_networkx_edges(self.G, pos, edgelist=arcs_normaux,
                              edge_color='gray', arrows=True, arrowsize=20)
        
        # Plus court chemin en rouge
        nx.draw_networkx_edges(self.G, pos, edgelist=arcs_solution,
                              edge_color='red', width=3, arrows=True, arrowsize=20)
        
        # Nœuds du chemin en rouge
        nx.draw_networkx_nodes(self.G, pos, nodelist=chemin,
                              node_color='lightcoral', node_size=1200)
        
        # Labels des arcs (poids)
        edge_labels = nx.get_edge_attributes(self.G, 'weight')
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels, font_size=10)
        
        cout_total = sum(self.G[u][v]['weight'] for u, v in arcs_solution)
        plt.title(f"Plus Court Chemin (PL)\nChemin: {' → '.join(chemin)}\nCoût: {cout_total}",
                 fontsize=14, fontweight='bold')
        plt.axis('off')
        plt.tight_layout()
        plt.show()

# ============================================================================
# 3. FLOT MAXIMAL - MODÈLE PL
# ============================================================================

class FlotMaximalPL:
    """
    Modèle PL pour le flot maximal
    
    Variables:
    - f_{uv} : flot sur l'arc (u,v) (variables réelles ≥ 0)
    
    Objectif: max Σ f_{sv} (maximiser le flot sortant de la source)
    
    Contraintes:
    - 0 ≤ f_{uv} ≤ c_{uv} (capacités)
    - Σ f_{uv} = Σ f_{vw} pour v ∉ {s,t} (conservation)
    """
    
    def __init__(self, graphe, source, puits):
        self.G = graphe
        self.source = source
        self.puits = puits
        self.sommets = list(graphe.nodes())
        self.arcs = list(graphe.edges(data=True))
        
        print(f"\n🚰 FLOT MAXIMAL - MODÈLE PL")
        print(f"Source: {source}, Puits: {puits}")
        print(f"Graphe: {len(self.sommets)} sommets, {len(self.arcs)} arcs")
    
    def resoudre_avec_pulp(self):
        """Résolution avec PuLP"""
        print(f"\n📊 Résolution avec PuLP...")
        
        # Création du problème
        prob = pulp.LpProblem("Flot_Maximal", pulp.LpMaximize)
        
        # Variables f_{uv}
        f = {}
        for u, v, data in self.arcs:
            f[u, v] = pulp.LpVariable(f"f_{u}_{v}", lowBound=0, 
                                     upBound=data['capacity'], cat='Continuous')
        
        # Fonction objectif: maximiser le flot sortant de la source
        flot_source = pulp.lpSum([f[u, v] for u, v, _ in self.arcs if u == self.source])
        prob += flot_source
        
        # Contraintes de conservation du flot
        for sommet in self.sommets:
            if sommet not in [self.source, self.puits]:
                flot_entrant = pulp.lpSum([f[u, v] for u, v, _ in self.arcs if v == sommet])
                flot_sortant = pulp.lpSum([f[u, v] for u, v, _ in self.arcs if u == sommet])
                prob += flot_entrant == flot_sortant
        
        # Résolution
        prob.solve(pulp.PULP_CBC_CMD(msg=0))
        
        if prob.status == pulp.LpStatusOptimal:
            # Extraction de la solution
            flots = {}
            flot_total = 0
            
            for u, v, data in self.arcs:
                flots[u, v] = f[u, v].value()
                if u == self.source:
                    flot_total += f[u, v].value()
            
            print(f"✅ Flot maximal trouvé!")
            print(f"Valeur du flot maximal: {flot_total}")
            print(f"\n🔄 Répartition des flots:")
            
            for (u, v), flot in flots.items():
                if flot > 0:
                    capacite = self.G[u][v]['capacity']
                    statut = "SATURÉ" if abs(flot - capacite) < 1e-6 else f"{flot/capacite*100:.1f}%"
                    print(f"  {u} → {v}: {flot:.2f}/{capacite} ({statut})")
            
            return flots, flot_total
        else:
            print("❌ Pas de solution trouvée")
            return None, None
    
    def visualiser_solution(self, flots, flot_total):
        """Visualise la solution du flot maximal"""
        if not flots:
            return
        
        plt.figure(figsize=(14, 10))
        pos = nx.spring_layout(self.G, seed=42)
        
        # Couleurs des nœuds
        node_colors = []
        for node in self.G.nodes():
            if node == self.source:
                node_colors.append('lightgreen')
            elif node == self.puits:
                node_colors.append('lightcoral')
            else:
                node_colors.append('lightblue')
        
        # Dessin des nœuds
        nx.draw_networkx_nodes(self.G, pos, node_color=node_colors, node_size=1500)
        
        # Dessin des arcs avec couleurs selon saturation
        for u, v, data in self.G.edges(data=True):
            capacite = data['capacity']
            flot = flots.get((u, v), 0)
            
            if abs(flot - capacite) < 1e-6:  # Arc saturé
                edge_color = 'red'
                width = 4
            elif flot > 1e-6:  # Arc avec flot
                edge_color = 'blue'
                width = 2
            else:  # Arc sans flot
                edge_color = 'gray'
                width = 1
            
            nx.draw_networkx_edges(self.G, pos, [(u, v)],
                                  edge_color=edge_color, width=width,
                                  arrows=True, arrowsize=20)
        
        # Labels des nœuds
        nx.draw_networkx_labels(self.G, pos, font_size=12, font_weight='bold')
        
        # Labels des arcs (flot/capacité)
        edge_labels = {}
        for (u, v), flot in flots.items():
            if flot > 1e-6:
                capacite = self.G[u][v]['capacity']
                edge_labels[(u, v)] = f"{flot:.1f}/{capacite}"
        
        nx.draw_networkx_edge_labels(self.G, pos, edge_labels, font_size=10)
        
        plt.title(f"Flot Maximal (PL)\nFlot maximal = {flot_total:.1f}",
                 fontsize=16, fontweight='bold')
        
        # Légende
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], color='lightgreen', marker='o', linestyle='None', 
                   markersize=10, label='Source'),
            Line2D([0], [0], color='lightcoral', marker='o', linestyle='None', 
                   markersize=10, label='Puits'),
            Line2D([0], [0], color='red', lw=4, label='Arc saturé'),
            Line2D([0], [0], color='blue', lw=2, label='Arc avec flot'),
            Line2D([0], [0], color='gray', lw=1, label='Arc sans flot')
        ]
        plt.legend(handles=legend_elements, loc='upper right')
        
        plt.axis('off')
        plt.tight_layout()
        plt.show()

# ============================================================================
# EXEMPLES D'APPLICATION
# ============================================================================

def exemple_coloration():
    """Exemple de coloration du cours"""
    print(f"\n" + "="*50)
    print("EXEMPLE 1: COLORATION DE GRAPHE")
    print("="*50)
    
    # Graphe de l'exemple du cours: A-B-C-D avec arêtes A-B, B-C, C-D, D-A
    G = nx.Graph()
    G.add_edges_from([('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')])
    
    coloration_model = ColorationPLNE(G, k_max=4)
    coloration, nb_chromatique = coloration_model.resoudre_avec_pulp()
    coloration_model.visualiser_solution(coloration)
    
    return coloration_model

def exemple_plus_court_chemin():
    """Exemple de plus court chemin du cours"""
    print(f"\n" + "="*50)
    print("EXEMPLE 2: PLUS COURT CHEMIN")
    print("="*50)
    
    # Graphe de l'exemple: s-a-b-t avec poids
    G = nx.DiGraph()
    arcs = [('s', 'a', 2), ('s', 'b', 5), ('a', 'b', 1), ('a', 't', 4), ('b', 't', 2)]
    G.add_weighted_edges_from(arcs)
    
    pcc_model = PlusCourtCheminPL(G, 's', 't')
    chemin, cout, arcs_sol = pcc_model.resoudre_avec_pulp()
    pcc_model.visualiser_solution(chemin, arcs_sol)
    
    return pcc_model

def exemple_flot_maximal():
    """Exemple de flot maximal du cours"""
    print(f"\n" + "="*50)
    print("EXEMPLE 3: FLOT MAXIMAL")
    print("="*50)
    
    # Graphe de l'exemple avec capacités
    G = nx.DiGraph()
    arcs = [('s', 'a', 10), ('s', 'b', 5), ('a', 'b', 15), ('a', 't', 10), ('b', 't', 10)]
    
    for u, v, cap in arcs:
        G.add_edge(u, v, capacity=cap)
    
    flot_model = FlotMaximalPL(G, 's', 't')
    flots, flot_max = flot_model.resoudre_avec_pulp()
    flot_model.visualiser_solution(flots, flot_max)
    
    return flot_model

# ============================================================================
# COMPARAISON AVEC NETWORKX
# ============================================================================

def comparaison_methodes():
    """Compare les résultats PL avec NetworkX"""
    print(f"\n" + "="*50)
    print("COMPARAISON PL vs NETWORKX")
    print("="*50)
    
    # Même graphe pour les trois problèmes
    G_coloration = nx.Graph()
    G_coloration.add_edges_from([('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')])
    
    G_chemin = nx.DiGraph()
    G_chemin.add_weighted_edges_from([('s', 'a', 2), ('s', 'b', 5), ('a', 'b', 1), ('a', 't', 4), ('b', 't', 2)])
    
    G_flot = nx.DiGraph()
    arcs_flot = [('s', 'a', 10), ('s', 'b', 5), ('a', 'b', 15), ('a', 't', 10), ('b', 't', 10)]
    for u, v, cap in arcs_flot:
        G_flot.add_edge(u, v, capacity=cap)
    
    print("\n🎨 COLORATION:")
    # NetworkX
    coloration_nx = nx.greedy_color(G_coloration, strategy='largest_first')
    nb_couleurs_nx = max(coloration_nx.values()) + 1
    print(f"  NetworkX (glouton): {nb_couleurs_nx} couleurs")
    
    # PL
    coloration_model = ColorationPLNE(G_coloration)
    _, nb_couleurs_pl = coloration_model.resoudre_avec_pulp()
    print(f"  PL (optimal): {nb_couleurs_pl} couleurs")
    
    print("\n🗺️ PLUS COURT CHEMIN:")
    # NetworkX
    chemin_nx = nx.dijkstra_path(G_chemin, 's', 't')
    cout_nx = nx.dijkstra_path_length(G_chemin, 's', 't')
    print(f"  NetworkX: {' → '.join(chemin_nx)}, coût = {cout_nx}")
    
    # PL
    pcc_model = PlusCourtCheminPL(G_chemin, 's', 't')
    chemin_pl, cout_pl, _ = pcc_model.resoudre_avec_pulp()
    print(f"  PL: {' → '.join(chemin_pl)}, coût = {cout_pl}")
    
    print("\n🚰 FLOT MAXIMAL:")
    # NetworkX
    flot_nx, _ = nx.maximum_flow(G_flot, 's', 't')
    print(f"  NetworkX: {flot_nx}")
    
    # PL
    flot_model = FlotMaximalPL(G_flot, 's', 't')
    _, flot_pl = flot_model.resoudre_avec_pulp()
    print(f"  PL: {flot_pl}")

# ============================================================================
# EXÉCUTION DES EXEMPLES
# ============================================================================

if __name__ == "__main__":
    # Vérification des dépendances
    try:
        import pulp
        print("✅ PuLP installé")
    except ImportError:
        print("❌ PuLP non installé. Installez avec: pip install pulp")
        exit(1)
    
    # Exécution des exemples
    print("\n🚀 EXÉCUTION DES EXEMPLES DU COURS")
    
    # Exemple 1: Coloration
    model1 = exemple_coloration()
    
    # Exemple 2: Plus court chemin  
    model2 = exemple_plus_court_chemin()
    
    # Exemple 3: Flot maximal
    model3 = exemple_flot_maximal()
    
    # Comparaison des méthodes
    comparaison_methodes()
    
    print(f"\n" + "="*70)
    print("📚 SYNTHÈSE")
    print("="*70)
    print("✅ Chaque problème de graphe a son équivalent en PL/PLNE")
    print("✅ Les modèles PL permettent d'utiliser des solveurs puissants")
    print("✅ Correspondance structure de graphe ↔ contraintes linéaires")
    print("✅ Solutions optimales garanties (vs heuristiques)")
    print("="*70)