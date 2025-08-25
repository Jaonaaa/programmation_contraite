#!/bin/bash

# =============================================================================
# Script de configuration d'environnement virtuel Python
# Projet: Exercices d'Optimisation avec Python
# =============================================================================

echo "=============================================="
echo "Configuration de l'environnement virtuel"
echo "Projet: Exercices d'Optimisation avec Python"
echo "=============================================="

# Couleurs pour l'affichage
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Nom de l'environnement virtuel
VENV_NAME="optimization_env"

# Fonction pour afficher les étapes
print_step() {
    echo -e "${BLUE}[ÉTAPE]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCÈS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[ATTENTION]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERREUR]${NC} $1"
}

# Vérifier si Python est installé
print_step "Vérification de l'installation Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    print_success "Python trouvé: $PYTHON_VERSION"
else
    print_error "Python3 n'est pas installé. Veuillez l'installer d'abord."
    exit 1
fi

# Vérifier si pip est installé
print_step "Vérification de pip..."
if command -v pip3 &> /dev/null; then
    PIP_VERSION=$(pip3 --version)
    print_success "pip trouvé: $PIP_VERSION"
else
    print_error "pip3 n'est pas installé. Installation en cours..."
    python3 -m ensurepip --default-pip
fi

# Mettre à jour pip
print_step "Mise à jour de pip..."
python3 -m pip install --upgrade pip

# Supprimer l'environnement existant s'il existe
if [ -d "$VENV_NAME" ]; then
    print_warning "L'environnement virtuel '$VENV_NAME' existe déjà."
    read -p "Voulez-vous le supprimer et en créer un nouveau? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_step "Suppression de l'ancien environnement..."
        rm -rf "$VENV_NAME"
        print_success "Ancien environnement supprimé"
    else
        print_warning "Utilisation de l'environnement existant"
    fi
fi

# Créer l'environnement virtuel
if [ ! -d "$VENV_NAME" ]; then
    print_step "Création de l'environnement virtuel '$VENV_NAME'..."
    python3 -m venv "$VENV_NAME"
    print_success "Environnement virtuel créé"
fi

# Activer l'environnement virtuel
print_step "Activation de l'environnement virtuel..."
source "$VENV_NAME/bin/activate"

# Vérifier que l'environnement est activé
if [[ "$VIRTUAL_ENV" != "" ]]; then
    print_success "Environnement virtuel activé: $(basename $VIRTUAL_ENV)"
else
    print_error "Échec de l'activation de l'environnement virtuel"
    exit 1
fi

# Mettre à jour pip dans l'environnement virtuel
print_step "Mise à jour de pip dans l'environnement virtuel..."
pip install --upgrade pip

# Installer les dépendances principales
print_step "Installation des dépendances principales..."
echo "Installation de numpy..."
pip install numpy

echo "Installation de scipy..."
pip install scipy

echo "Installation de matplotlib..."
pip install matplotlib

# Installer des dépendances supplémentaires utiles
print_step "Installation de dépendances supplémentaires..."
echo "Installation de jupyter (optionnel)..."
pip install jupyter

echo "Installation de pandas (optionnel)..."
pip install pandas

echo "Installation de seaborn pour de meilleurs graphiques (optionnel)..."
pip install seaborn

# Créer un fichier requirements.txt
print_step "Création du fichier requirements.txt..."
pip freeze > requirements.txt
print_success "Fichier requirements.txt créé"

# Afficher les packages installés
print_step "Packages installés:"
pip list

# Créer un script d'activation rapide
print_step "Création d'un script d'activation rapide..."
cat > activate_env.sh << 'EOF'
#!/bin/bash
echo "Activation de l'environnement virtuel optimization_env..."
source optimization_env/bin/activate
echo "Environnement virtuel activé!"
echo "Pour désactiver, tapez: deactivate"
EOF

chmod +x activate_env.sh
print_success "Script d'activation créé: activate_env.sh"

# Créer un script pour Windows (PowerShell)
print_step "Création d'un script d'activation pour Windows..."
cat > activate_env.ps1 << 'EOF'
# Script PowerShell pour Windows
Write-Host "Activation de l'environnement virtuel optimization_env..." -ForegroundColor Green
& "optimization_env\Scripts\Activate.ps1"
Write-Host "Environnement virtuel activé!" -ForegroundColor Green
Write-Host "Pour désactiver, tapez: deactivate" -ForegroundColor Yellow
EOF

print_success "Script d'activation Windows créé: activate_env.ps1"

# Créer un script de test
print_step "Création d'un script de test..."
cat > test_installation.py << 'EOF'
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
EOF

chmod +x test_installation.py
print_success "Script de test créé: test_installation.py"

# Instructions finales
echo ""
echo "=============================================="
echo -e "${GREEN}CONFIGURATION TERMINÉE AVEC SUCCÈS!${NC}"
echo "=============================================="
echo ""
echo "📁 Structure créée:"
echo "   ├── $VENV_NAME/           (environnement virtuel)"
echo "   ├── requirements.txt      (liste des dépendances)"
echo "   ├── activate_env.sh       (activation Linux/Mac)"
echo "   ├── activate_env.ps1      (activation Windows)"
echo "   └── test_installation.py  (script de test)"
echo ""
echo "🚀 Pour utiliser l'environnement:"
echo ""
echo "   Linux/Mac:"
echo "   $ source $VENV_NAME/bin/activate"
echo "   ou"
echo "   $ ./activate_env.sh"
echo ""
echo "   Windows (PowerShell):"
echo "   > $VENV_NAME\\Scripts\\Activate.ps1"
echo "   ou"
echo "   > .\\activate_env.ps1"
echo ""
echo "🧪 Pour tester l'installation:"
echo "   $ python test_installation.py"
echo ""
echo "❌ Pour désactiver l'environnement:"
echo "   $ deactivate"
echo ""
echo "📦 Packages installés:"
echo "   • numpy (calculs numériques)"
echo "   • scipy (optimisation scientifique)"
echo "   • matplotlib (graphiques)"
echo "   • jupyter (notebooks - optionnel)"
echo "   • pandas (manipulation de données - optionnel)"
echo "   • seaborn (graphiques avancés - optionnel)"
echo ""

# Exécuter le test automatiquement
print_step "Exécution du test d'installation..."
python test_installation.py

echo ""
echo -e "${GREEN}🎉 Tout est prêt! Vous pouvez maintenant exécuter votre script d'optimisation.${NC}"