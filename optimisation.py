"""
Exercices d'Optimisation avec Python
Heriniaina Razafinjatovo

Dépendances requises:
pip install numpy scipy matplotlib

Ce script contient toutes les solutions des exercices d'optimisation
"""

import numpy as np
from scipy.optimize import minimize, linprog
import matplotlib.pyplot as plt

print("=" * 60)
print("EXERCICES D'OPTIMISATION AVEC PYTHON")
print("=" * 60)

# ================================================================
# 1. OPTIMISATION SANS CONTRAINTES
# ================================================================

print("\n1. OPTIMISATION SANS CONTRAINTES")
print("-" * 40)

# Exercice 1
print("\nExercice 1: Minimiser f(x,y) = (x-1)² + (y-2)² + xy")
print("-" * 50)

def f1(vars):
    """Fonction f(x,y) = (x-1)² + (y-2)² + xy"""
    x, y = vars
    return (x - 1)**2 + (y - 2)**2 + x*y

# Point initial
x0_1 = [0, 0]

# Optimisation avec BFGS
result1 = minimize(f1, x0_1, method='BFGS')

print(f"Solution optimale: x = {result1.x[0]:.4f}, y = {result1.x[1]:.4f}")
print(f"Valeur minimale: f(x*,y*) = {result1.fun:.4f}")
print(f"Succès: {result1.success}")
print(f"Nombre d'itérations: {result1.nit}")

# Exercice 2
print("\nExercice 2: Minimiser C(x,y) = x² + y² - 3x - 4y + xy")
print("-" * 50)

def cost_function(vars):
    """Fonction de coût C(x,y) = x² + y² - 3x - 4y + xy"""
    x, y = vars
    return x**2 + y**2 - 3*x - 4*y + x*y

# Point initial
x0_2 = [0, 0]

# Optimisation
result2 = minimize(cost_function, x0_2, method='BFGS')

print(f"Valeurs optimales des flux:")
print(f"x = {result2.x[0]:.4f}")
print(f"y = {result2.x[1]:.4f}")
print(f"Coût minimal: C(x*,y*) = {result2.fun:.4f}")

# ================================================================
# 2. OPTIMISATION AVEC CONTRAINTES
# ================================================================

print("\n\n2. OPTIMISATION AVEC CONTRAINTES")
print("-" * 40)

# Exercice 3
print("\nExercice 3: Minimiser f(x,y) = (x-2)² + (y+1)² sous x + 2y = 3")
print("-" * 60)

def f3(vars):
    """Fonction f(x,y) = (x-2)² + (y+1)²"""
    x, y = vars
    return (x - 2)**2 + (y + 1)**2

def constraint3(vars):
    """Contrainte: x + 2y = 3"""
    x, y = vars
    return x + 2*y - 3

# Définition de la contrainte d'égalité
constraint_eq3 = {'type': 'eq', 'fun': constraint3}

# Point initial
x0_3 = [1, 1]

# Optimisation avec contraintes
result3 = minimize(f3, x0_3, method='SLSQP', constraints=[constraint_eq3])

print(f"Solution optimale: x = {result3.x[0]:.4f}, y = {result3.x[1]:.4f}")
print(f"Valeur minimale: f(x*,y*) = {result3.fun:.4f}")
print(f"Vérification contrainte: x + 2y = {result3.x[0] + 2*result3.x[1]:.4f}")

# Exercice 4
print("\nExercice 4: Répartition de charge - Minimiser L(x,y) = 3x² + 2y² + xy sous x + y = 100")
print("-" * 80)

def load_function(vars):
    """Fonction de charge L(x,y) = 3x² + 2y² + xy"""
    x, y = vars
    return 3*x**2 + 2*y**2 + x*y

def constraint4(vars):
    """Contrainte: x + y = 100"""
    x, y = vars
    return x + y - 100

# Définition de la contrainte d'égalité
constraint_eq4 = {'type': 'eq', 'fun': constraint4}

# Point initial
x0_4 = [50, 50]

# Optimisation
result4 = minimize(load_function, x0_4, method='SLSQP', constraints=[constraint_eq4])

print(f"Répartition optimale des charges:")
print(f"Serveur 1: x = {result4.x[0]:.4f}")
print(f"Serveur 2: y = {result4.x[1]:.4f}")
print(f"Charge minimale: L(x*,y*) = {result4.fun:.4f}")
print(f"Vérification contrainte: x + y = {result4.x[0] + result4.x[1]:.4f}")

# ================================================================
# 3. PROGRAMMATION LINÉAIRE
# ================================================================

print("\n\n3. PROGRAMMATION LINÉAIRE")
print("-" * 30)

# Exercice 5
print("\nExercice 5: Maximiser Z = 3x + 2y sous contraintes linéaires")
print("-" * 55)

# Coefficients de la fonction objectif (on minimise -Z pour maximiser Z)
c5 = [-3, -2]  # Changement de signe pour maximisation

# Contraintes d'inégalité: Ax ≤ b
A_ub5 = [
    [1, 1],   # x + y ≤ 4
    [1, 0],   # x ≤ 2
    [0, 1]    # y ≤ 3
]
b_ub5 = [4, 2, 3]

# Bornes des variables (x ≥ 0, y ≥ 0)
bounds5 = [(0, None), (0, None)]

# Résolution
result5 = linprog(c5, A_ub=A_ub5, b_ub=b_ub5, bounds=bounds5, method='highs')

print(f"Solution optimale:")
print(f"x = {result5.x[0]:.4f}")
print(f"y = {result5.x[1]:.4f}")
print(f"Valeur maximale de Z = {-result5.fun:.4f}")  # On reprend le signe original
print(f"Succès: {result5.success}")

# Exercice 6
print("\nExercice 6: Optimisation data center")
print("-" * 35)

print("Variables:")
print("x₁ = nombre de tâches CPU")
print("x₂ = nombre de tâches I/O")
print()

# Coefficients de la fonction objectif (maximiser gain = 5x₁ + 4x₂)
c6 = [-5, -4]  # Changement de signe pour maximisation

# Contraintes d'inégalité: Ax ≤ b
A_ub6 = [
    [3, 2],   # 3x₁ + 2x₂ ≤ 18 (CPU)
    [1, 2]    # 1x₁ + 2x₂ ≤ 12 (I/O)
]
b_ub6 = [18, 12]

# Bornes des variables (x₁ ≥ 0, x₂ ≥ 0)
bounds6 = [(0, None), (0, None)]

# Résolution
result6 = linprog(c6, A_ub=A_ub6, b_ub=b_ub6, bounds=bounds6, method='highs')

print(f"Solution optimale:")
print(f"Tâches CPU: x₁ = {result6.x[0]:.4f}")
print(f"Tâches I/O: x₂ = {result6.x[1]:.4f}")
print(f"Gain maximal = {-result6.fun:.4f}")

# Vérification des contraintes
cpu_used = 3*result6.x[0] + 2*result6.x[1]
io_used = 1*result6.x[0] + 2*result6.x[1]
print(f"\nUtilisation des ressources:")
print(f"CPU utilisé: {cpu_used:.2f}/18 ({cpu_used/18*100:.1f}%)")
print(f"I/O utilisé: {io_used:.2f}/12 ({io_used/12*100:.1f}%)")

# ================================================================
# 4. VISUALISATIONS (BONUS)
# ================================================================

print("\n\n4. VISUALISATIONS")
print("-" * 20)

# Visualisation de l'Exercice 1
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))

# Exercice 1: Contour plot
x_range = np.linspace(-2, 4, 100)
y_range = np.linspace(-1, 5, 100)
X, Y = np.meshgrid(x_range, y_range)
Z1 = (X - 1)**2 + (Y - 2)**2 + X*Y

contour1 = ax1.contour(X, Y, Z1, levels=20)
ax1.plot(result1.x[0], result1.x[1], 'ro', markersize=8, label=f'Optimum ({result1.x[0]:.2f}, {result1.x[1]:.2f})')
ax1.set_title('Exercice 1: f(x,y) = (x-1)² + (y-2)² + xy')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Exercice 2: Contour plot
Z2 = X**2 + Y**2 - 3*X - 4*Y + X*Y
contour2 = ax2.contour(X, Y, Z2, levels=20)
ax2.plot(result2.x[0], result2.x[1], 'ro', markersize=8, label=f'Optimum ({result2.x[0]:.2f}, {result2.x[1]:.2f})')
ax2.set_title('Exercice 2: C(x,y) = x² + y² - 3x - 4y + xy')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Exercice 5: Région admissible
x_plot = np.linspace(0, 3, 100)
y1 = 4 - x_plot  # x + y ≤ 4
y2 = np.full_like(x_plot, 2)  # x ≤ 2
y3 = np.full_like(x_plot, 3)  # y ≤ 3

ax3.fill_between(x_plot, 0, np.minimum(np.minimum(y1, y3), 2), 
                where=(x_plot <= 2), alpha=0.3, color='lightblue', label='Région admissible')
ax3.plot([0, 2, 2, 1, 0], [0, 0, 2, 3, 4], 'b-', linewidth=2)
ax3.plot(result5.x[0], result5.x[1], 'ro', markersize=10, label=f'Optimum ({result5.x[0]:.0f}, {result5.x[1]:.0f})')
ax3.set_xlim(0, 3)
ax3.set_ylim(0, 4)
ax3.set_title('Exercice 5: Programmation linéaire')
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.legend()
ax3.grid(True, alpha=0.3)

# Exercice 6: Ressources data center
categories = ['Tâches CPU', 'Tâches I/O']
values = [result6.x[0], result6.x[1]]
colors = ['skyblue', 'lightcoral']

bars = ax4.bar(categories, values, color=colors, alpha=0.7)
ax4.set_title('Exercice 6: Allocation optimale des tâches')
ax4.set_ylabel('Nombre de tâches')
ax4.grid(True, alpha=0.3, axis='y')

# Ajout des valeurs sur les barres
for bar, value in zip(bars, values):
    height = bar.get_height()
    ax4.text(bar.get_x() + bar.get_width()/2., height + 0.1,
             f'{value:.1f}', ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.show()

print("\nGraphiques générés avec succès!")
print("\n" + "="*60)
print("RÉSUMÉ DES RÉSULTATS")
print("="*60)
print(f"Ex1: Minimum en ({result1.x[0]:.4f}, {result1.x[1]:.4f}), f = {result1.fun:.4f}")
print(f"Ex2: Minimum en ({result2.x[0]:.4f}, {result2.x[1]:.4f}), C = {result2.fun:.4f}")
print(f"Ex3: Minimum en ({result3.x[0]:.4f}, {result3.x[1]:.4f}), f = {result3.fun:.4f}")
print(f"Ex4: Répartition ({result4.x[0]:.1f}, {result4.x[1]:.1f}), L = {result4.fun:.4f}")
print(f"Ex5: Maximum en ({result5.x[0]:.0f}, {result5.x[1]:.0f}), Z = {-result5.fun:.0f}")
print(f"Ex6: Allocation ({result6.x[0]:.1f}, {result6.x[1]:.1f}), Gain = {-result6.fun:.1f}")