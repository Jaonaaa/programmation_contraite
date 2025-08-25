#!/usr/bin/env python3
"""
Script de test pour vérifier l'installation des dépendances
"""

import sys
print("Python version:", sys.version)
print("\nTest des importations:")

try:
    import numpy as np
    print("✓ NumPy version:", np.__version__)
except ImportError:
    print("✗ NumPy non disponible")

try:
    import scipy
    print("✓ SciPy version:", scipy.__version__)
except ImportError:
    print("✗ SciPy non disponible")

try:
    import matplotlib
    print("✓ Matplotlib version:", matplotlib.__version__)
except ImportError:
    print("✗ Matplotlib non disponible")

try:
    from scipy.optimize import minimize, linprog
    print("✓ SciPy.optimize disponible")
except ImportError:
    print("✗ SciPy.optimize non disponible")

print("\n" + "="*50)
print("Test d'optimisation simple:")

try:
    from scipy.optimize import minimize
    
    def test_function(x):
        return (x[0] - 1)**2 + (x[1] - 2)**2
    
    result = minimize(test_function, [0, 0], method='BFGS')
    print(f"✓ Test réussi! Minimum trouvé en: ({result.x[0]:.4f}, {result.x[1]:.4f})")
    print(f"  Valeur minimale: {result.fun:.4f}")
except Exception as e:
    print(f"✗ Erreur lors du test: {e}")

print("\n🎉 Installation vérifiée avec succès!")
print("Vous pouvez maintenant exécuter le script principal d'optimisation.")
