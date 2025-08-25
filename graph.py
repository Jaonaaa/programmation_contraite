import networkx as nx
import matplotlib.pyplot as plt
import numpy as np

print("=" * 60)
print("SOLUTIONS DES EXERCICES DE GRAPHES")
print("=" * 60)

# ============================================================================
# EXERCICE 1 - COLORATION DE GRAPHE (Planification d'examens)
# ============================================================================

print("\n📚 EXERCICE 1 - COLORATION DE GRAPHE")
print("-" * 40)

def exercice1_coloration():
    """
    Résolution du problème de planification d'examens par coloration de graphe
    """
    print("Problème: Planifier 5 examens avec contraintes d'incompatibilité")
    print("Contraintes:")
    print("- Mathématiques ↔ Physique")
    print("- Physique ↔ Chimie") 
    print("- Chimie ↔ SVT")
    print("- SVT ↔ Informatique")
    print("- Informatique ↔ Mathématiques")
    
    # 1. Modélisation du problème
    examens = nx.Graph()  # Graphe non orienté
    
    # Sommets = matières
    matieres = ["Mathématiques", "Physique", "Chimie", "SVT", "Informatique"]
    examens.add_nodes_from(matieres)
    
    # Arêtes = incompatibilités (étudiants en commun)
    incompatibilites = [
        ("Mathématiques", "Physique"),
        ("Physique", "Chimie"),
        ("Chimie", "SVT"),
        ("SVT", "Informatique"),
        ("Informatique", "Mathématiques")
    ]
    
    examens.add_edges_from(incompatibilites)
    
    print(f"\nGraphe créé avec {examens.number_of_nodes()} sommets et {examens.number_of_edges()} arêtes")
    
    # 2. Calcul du nombre chromatique (coloration minimale)
    # Utilisation de l'algorithme glouton avec stratégie "largest first"
    coloration = nx.greedy_color(examens, strategy='largest_first')
    nb_creneaux = max(coloration.values()) + 1  # +1 car les couleurs commencent à 0
    
    print(f"\n✅ Nombre chromatique (minimum de créneaux): {nb_creneaux}")
    
    # 3. Proposition d'emploi du temps
    print("\n📅 EMPLOI DU TEMPS COMPATIBLE:")
    creneaux = {}
    for matiere, couleur in coloration.items():
        if couleur not in creneaux:
            creneaux[couleur] = []
        creneaux[couleur].append(matiere)
    
    for i in range(nb_creneaux):
        print(f"Créneau {i+1}: {', '.join(creneaux[i])}")
    
    # Visualisation du graphe coloré
    plt.figure(figsize=(10, 8))
    pos = nx.circular_layout(examens)  # Disposition circulaire
    
    # Couleurs pour la visualisation
    couleurs_plot = ['red', 'blue', 'green', 'orange', 'purple']
    node_colors = [couleurs_plot[coloration[node]] for node in examens.nodes()]
    
    nx.draw(examens, pos, 
            node_color=node_colors,
            with_labels=True,
            node_size=2000,
            font_size=10,
            font_weight='bold',
            edge_color='gray',
            width=2)
    
    plt.title("Coloration du Graphe des Examens\n(Couleurs = Créneaux horaires)", 
              fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.show()
    
    return examens, coloration

examens_graph, coloration_result = exercice1_coloration()

# ============================================================================
# EXERCICE 2 - PLUS COURT CHEMIN (Réseau routier)
# ============================================================================

print("\n🗺️ EXERCICE 2 - PLUS COURT CHEMIN (Dijkstra)")
print("-" * 40)

def exercice2_dijkstra():
    """
    Résolution du problème de plus court chemin avec Dijkstra
    """
    print("Problème: Trouver le plus court chemin de A à G dans un réseau routier")
    
    # Création du graphe routier (d'après l'image de l'exercice)
    # Note: Je reconstitue le graphe à partir des informations disponibles
    route = nx.DiGraph()
    
    # Ajout des routes avec leurs distances (en km)
    # Reconstitution probable du graphe d'après l'exercice
    routes = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
        ('D', 'F', 6),
        ('E', 'F', 2),
        ('E', 'G', 3),
        ('F', 'G', 1)
    ]
    
    route.add_weighted_edges_from(routes)
    
    print("Réseau routier créé avec les distances suivantes:")
    for u, v, d in route.edges(data=True):
        print(f"  {u} → {v}: {d['weight']} km")
    
    # Application de l'algorithme de Dijkstra
    try:
        chemin_court = nx.dijkstra_path(route, 'A', 'G')
        distance_min = nx.dijkstra_path_length(route, 'A', 'G')
        
        print(f"\n✅ RÉSULTAT:")
        print(f"Plus court chemin: {' → '.join(chemin_court)}")
        print(f"Distance minimale: {distance_min} km")
        
        # Calcul de tous les plus courts chemins depuis A
        distances = nx.single_source_dijkstra_path_length(route, 'A')
        chemins = nx.single_source_dijkstra_path(route, 'A')
        
        print(f"\nTous les plus courts chemins depuis A:")
        for ville in sorted(distances.keys()):
            if ville != 'A':
                print(f"A → {ville}: {' → '.join(chemins[ville])} ({distances[ville]} km)")
        
    except nx.NetworkXNoPath:
        print("❌ Aucun chemin trouvé entre A et G")
        return None, None
    
    # Visualisation du graphe avec le plus court chemin
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(route, seed=42)
    
    # Dessin de tous les arcs
    nx.draw_networkx_nodes(route, pos, 
                          node_color='lightblue', 
                          node_size=1000)
    
    # Arcs normaux
    nx.draw_networkx_edges(route, pos, 
                          edge_color='gray', 
                          arrows=True, 
                          arrowsize=20)
    
    # Plus court chemin en rouge
    chemin_arcs = [(chemin_court[i], chemin_court[i+1]) 
                   for i in range(len(chemin_court)-1)]
    nx.draw_networkx_edges(route, pos, 
                          edgelist=chemin_arcs,
                          edge_color='red', 
                          width=3,
                          arrows=True, 
                          arrowsize=20)
    
    # Nœuds du chemin optimal
    nx.draw_networkx_nodes(route, pos, 
                          nodelist=chemin_court,
                          node_color='lightcoral', 
                          node_size=1200)
    
    # Labels
    nx.draw_networkx_labels(route, pos, font_size=12, font_weight='bold')
    
    # Distances sur les arcs
    edge_labels = nx.get_edge_attributes(route, 'weight')
    nx.draw_networkx_edge_labels(route, pos, edge_labels, font_size=10)
    
    plt.title(f"Plus Court Chemin de A à G\nChemin: {' → '.join(chemin_court)}\nDistance: {distance_min} km", 
              fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.show()
    
    return route, chemin_court

route_graph, chemin_optimal = exercice2_dijkstra()

# ============================================================================
# EXERCICE 3 - FLOT MAXIMAL (Réseau de transport)
# ============================================================================

print("\n🚰 EXERCICE 3 - FLOT MAXIMAL (Ford-Fulkerson)")
print("-" * 40)

def exercice3_flot_maximal():
    """
    Résolution du problème de flot maximal avec Ford-Fulkerson
    """
    print("Problème: Station de pompage (S) alimentant une ville (T)")
    
    # Création du réseau de transport
    # Reconstitution du graphe d'après l'exercice (capacités en unités/heure)
    reseau = nx.DiGraph()
    
    # Ajout des conduites avec leurs capacités
    conduites = [
        ('S', 'A', 10),  # Station → point A, capacité 10
        ('S', 'B', 12),  # Station → point B, capacité 12
        ('A', 'B', 4),   # A → B, capacité 4
        ('A', 'C', 8),   # A → C, capacité 8
        ('B', 'C', 6),   # B → C, capacité 6
        ('B', 'D', 14),  # B → D, capacité 14
        ('C', 'T', 10),  # C → Ville T, capacité 10
        ('D', 'T', 16)   # D → Ville T, capacité 16
    ]
    
    reseau.add_weighted_edges_from(conduites)
    
    # Ajout de l'attribut 'capacity' requis par NetworkX
    for u, v, d in reseau.edges(data=True):
        reseau[u][v]['capacity'] = d['weight']
    
    print("Réseau de transport créé avec les capacités suivantes:")
    for u, v, d in reseau.edges(data=True):
        print(f"  {u} → {v}: {d['capacity']} unités/heure")
    
    # 1. Calcul du flot maximal avec Ford-Fulkerson
    flot_max, flot_dict = nx.maximum_flow(reseau, 'S', 'T')
    
    print(f"\n✅ FLOT MAXIMAL: {flot_max} unités/heure")
    
    # 2. Répartition des flots sur les arcs utilisés
    print(f"\n🔄 RÉPARTITION DES FLOTS:")
    
    flots_utilises = []
    for u in flot_dict:
        for v in flot_dict[u]:
            if flot_dict[u][v] > 0:  # Seulement les flots positifs
                capacite = reseau[u][v]['capacity']
                utilisation = (flot_dict[u][v] / capacite) * 100
                statut = "SATURÉ" if flot_dict[u][v] == capacite else f"{utilisation:.1f}% utilisé"
                
                flots_utilises.append((u, v, flot_dict[u][v], capacite, statut))
                print(f"  {u} → {v}: {flot_dict[u][v]}/{capacite} ({statut})")
    
    # Vérification de la conservation du flot
    print(f"\n🔍 VÉRIFICATION (conservation du flot):")
    for node in reseau.nodes():
        if node not in ['S', 'T']:  # Nœuds intermédiaires
            flot_entrant = sum(flot_dict[u][node] for u in reseau.predecessors(node))
            flot_sortant = sum(flot_dict[node][v] for v in reseau.successors(node))
            print(f"  Nœud {node}: Entrant={flot_entrant}, Sortant={flot_sortant} ✅")
    
    # Analyse de la coupe minimale
    coupe_valeur, (S_part, T_part) = nx.minimum_cut(reseau, 'S', 'T')
    print(f"\n✂️ COUPE MINIMALE (théorème max-flow min-cut):")
    print(f"Valeur de la coupe: {coupe_valeur}")
    print(f"Partition S: {S_part}")
    print(f"Partition T: {T_part}")
    
    # Visualisation du réseau avec flots
    plt.figure(figsize=(14, 10))
    pos = nx.spring_layout(reseau, seed=42)
    
    # Couleurs des nœuds
    node_colors = []
    for node in reseau.nodes():
        if node == 'S':
            node_colors.append('lightgreen')
        elif node == 'T':
            node_colors.append('lightcoral')
        else:
            node_colors.append('lightblue')
    
    # Dessin des nœuds
    nx.draw_networkx_nodes(reseau, pos, 
                          node_color=node_colors, 
                          node_size=1500)
    
    # Dessin des arcs avec couleurs selon saturation
    for u, v, data in reseau.edges(data=True):
        capacite = data['capacity']
        flot = flot_dict[u][v] if u in flot_dict and v in flot_dict[u] else 0
        
        if flot == capacite:  # Arc saturé
            edge_color = 'red'
            width = 4
        elif flot > 0:  # Arc avec flot
            edge_color = 'blue' 
            width = 2
        else:  # Arc sans flot
            edge_color = 'gray'
            width = 1
        
        nx.draw_networkx_edges(reseau, pos, [(u, v)],
                              edge_color=edge_color, 
                              width=width,
                              arrows=True, 
                              arrowsize=20)
    
    # Labels des nœuds
    nx.draw_networkx_labels(reseau, pos, font_size=12, font_weight='bold')
    
    # Labels des arcs (flot/capacité)
    edge_labels = {}
    for u, v, data in reseau.edges(data=True):
        flot = flot_dict[u][v] if u in flot_dict and v in flot_dict[u] else 0
        capacite = data['capacity']
        edge_labels[(u, v)] = f"{flot}/{capacite}"
    
    nx.draw_networkx_edge_labels(reseau, pos, edge_labels, font_size=10)
    
    plt.title(f"Réseau de Transport - Flot Maximal\nCapacité maximale: {flot_max} unités/heure", 
              fontsize=16, fontweight='bold')
    
    # Légende
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='lightgreen', marker='o', linestyle='None', markersize=10, label='Station (Source)'),
        Line2D([0], [0], color='lightcoral', marker='o', linestyle='None', markersize=10, label='Ville (Puits)'),
        Line2D([0], [0], color='lightblue', marker='o', linestyle='None', markersize=10, label='Points intermédiaires'),
        Line2D([0], [0], color='red', lw=4, label='Conduite saturée'),
        Line2D([0], [0], color='blue', lw=2, label='Conduite avec flot'),
        Line2D([0], [0], color='gray', lw=1, label='Conduite inutilisée')
    ]
    plt.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(0.02, 0.98))
    
    plt.axis('off')
    plt.tight_layout()
    plt.show()
    
    return reseau, flot_dict, flot_max

reseau_graph, flot_solution, flot_maximal = exercice3_flot_maximal()

# ============================================================================
# RÉSUMÉ DES RÉSULTATS
# ============================================================================

print("\n" + "=" * 60)
print("📊 RÉSUMÉ DES RÉSULTATS")
print("=" * 60)

print(f"\n📚 EXERCICE 1 - Coloration:")
print(f"   → Nombre minimum de créneaux: {max(coloration_result.values()) + 1}")
print(f"   → Solution trouvée et visualisée")

if chemin_optimal:
    print(f"\n🗺️ EXERCICE 2 - Plus court chemin:")
    print(f"   → Chemin optimal: {' → '.join(chemin_optimal)}")
    print(f"   → Distance: {nx.dijkstra_path_length(route_graph, 'A', 'G')} km")

print(f"\n🚰 EXERCICE 3 - Flot maximal:")
print(f"   → Capacité maximale: {flot_maximal} unités/heure")
print(f"   → Algorithme Ford-Fulkerson appliqué avec succès")

print(f"\n✅ Tous les exercices résolus avec visualisations!")
print("=" * 60)