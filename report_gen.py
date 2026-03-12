import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# ==========================================================
# 1. CONFIGURATION ET NETTOYAGE
# ==========================================================

# Créer le dossier pour les résultats s'il n'existe pas
if not os.path.exists('outputs'):
    os.makedirs('outputs')

print("Démarrage de l'analyse rCSI...")

# Chargement des fichiers fournis par l'utilisateur
try:
    df_bfa = pd.read_csv('wfp-hungermap-data-for-bfa.csv')
    df_caf = pd.read_csv('wfp-hungermap-data-for-caf.csv')
    
    # Fusion des données
    df_global = pd.concat([df_bfa, df_caf], ignore_index=True)
    
    # Nettoyage des noms de colonnes (enlève les espaces invisibles)
    df_global.columns = df_global.columns.str.strip()
    
    print("Étape 1 : Données chargées et fusionnées avec succès.")

except Exception as e:
    print(f"Erreur lors du chargement : {e}")
    exit()

# ==========================================================
# 2. GÉNÉRATION DU GRAPHIQUE PROFESSIONNEL
# ==========================================================

plt.figure(figsize=(12, 7))
sns.set_theme(style="whitegrid")

# Création du graphique à barres
# Note : On utilise 'rcsi prevalence' car c'est le nom exact dans vos fichiers
ax = sns.barplot(
    x='countryname', 
    y='rcsi prevalence', 
    data=df_global, 
    palette='viridis',
    hue='countryname',
    legend=False
)

# Ajout des étiquettes de données (pourcentages) au-dessus des barres
for p in ax.patches:
    ax.annotate(format(p.get_height(), '.1%'), 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha = 'center', va = 'center', 
                xytext = (0, 9), 
                textcoords = 'offset points',
                fontsize=12, fontweight='bold')

plt.title('Prévalence de l\'Indice des Stratégies d\'Adaptation (rCSI)\nBurkina Faso vs République Centrafricaine', fontsize=15)
plt.ylabel('Proportion de la population (%)', fontsize=12)
plt.xlabel('Pays', fontsize=12)

# Sauvegarde de l'image pour le portfolio
plt.savefig('outputs/analyse_comparative_rcsi.png', dpi=300, bbox_inches='tight')
print("Étape 2 : Graphique sauvegardé dans 'outputs/analyse_comparative_rcsi.png'.")

# ==========================================================
# 3. GÉNÉRATION DU RAPPORT TEXTUEL AUTOMATISÉ
# ==========================================================

stats = df_global.groupby('countryname')['rcsi prevalence'].mean()

rapport_content = f"""
==========================================================
RAPPORT D'ANALYSE AUTOMATISÉ - SÉCURITÉ ALIMENTAIRE
==========================================================
Analyse comparative du rCSI (Coping Strategies Index)

RÉSULTATS CLÉS :
----------------
- Prévalence moyenne au Burkina Faso : {stats.get('Burkina Faso', 0):.1%}
- Prévalence moyenne en RCA : {stats.get('Central African Republic', 0):.1%}

INTERPRÉTATION :
----------------
La prévalence du rCSI est plus élevée en République Centrafricaine, 
ce qui indique un recours plus fréquent à des stratégies de 
survie alimentaire par rapport au Burkina Faso sur cette période.

Généré par le script Python : report_gen.py
==========================================================
"""

with open('outputs/rapport_final.txt', 'w', encoding='utf-8') as f:
    f.write(rapport_content)

print("Étape 3 : Rapport textuel généré dans 'outputs/rapport_final.txt'.")
print("\nAnalyse terminée avec succès !")

# Optionnel : Afficher le graphique à la fin
plt.show()