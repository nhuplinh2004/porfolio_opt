# Optimisation de Portefeuille en Python – Frontière efficiente & portefeuilles classiques
Application de la théorie moderne du portefeuille en Python (Modern Portfolio Theory) : comparaison des portefeuilles à variance minimale, rendement cible (8 %) et ratio de Sharpe maximal sur 5 ETFs (`SPY`, `QQQ`, `VTI`, `BND`, `GLD`). Visualisation de la frontière efficiente.

## 1. Objectif du projet
- Illustrer le raisonnement **rendement/risque** à travers un cas réel.
- Mettre en pratique l’**allocation d’actifs** via Python.
- Générer des visualisations claires (poids optimaux, frontière efficiente).

## 2. Univers d’investissement
| ETF | Type d’actif | Rôle dans le portefeuille |
|------|---------------|---------------------------|
| **SPY** | Actions US large-cap | Représente le marché actions global |
| **QQQ** | Actions technologiques | Croissance / innovation |
| **VTI** | Marché actions US total | Diversification large |
| **BND** | Obligations US | Stabilité, réduction du risque |
| **GLD** | Or | Couverture contre l’inflation / actif défensif |

Données téléchargées depuis **Yahoo Finance** (`yfinance`), sur les **5 dernières années**.

## 3. Méthodologie (correspond aux étapes du code)

1. Téléchargement des **prix journaliers** via `yfinance` sur les 5 dernières années.  
2. Calcul des **rendements logarithmiques quotidiens** et suppression des valeurs manquantes.  
3. Annualisation des **rendements moyens** et de la **matrice de covariance**.  
4. Définition des fonctions de portefeuille :  
   - Rendement attendu  
   - Volatilité  
   - Ratio de Sharpe  
5. Contraintes appliquées :  
   - Somme des poids = 1  
   - Bornes individuelles entre **0 et 40 %** (portefeuille *long-only*)  
6. Optimisation A : **Maximisation du ratio de Sharpe**.  
Objectif : maximiser le rendement excédentaire par unité de risque.  

$$
\max_{w}\; \frac{w^T \mu - r_f}{\sqrt{w^T \Sigma w}}
\quad \text{s.c.} \quad
\sum_i w_i = 1,\; 0 \le w_i \le 0.4
$$  

où **μ** est le vecteur des rendements espérés, **rₓ** le taux sans risque (2 %), et **Σ** la matrice de covariance.  

7. Optimisation B : **Variance minimale**.  
Objectif : réduire la volatilité totale du portefeuille.

$$
\min_{w}\; w^T \Sigma w
\quad \text{s.c.} \quad
\sum_i w_i = 1,\; 0 \le w_i \le 0.4
$$  

8. Optimisation C : **Rendement cible (8%)**, minimisation du risque.  
Objectif : atteindre un rendement annuel attendu de **8 %** tout en minimisant le risque associé.  

$$
\min_{w}\; w^T \Sigma w
\quad \text{s.c.} \quad
w^T \mu = 0.08,\; \sum_i w_i = 1,\; 0 \le w_i \le 0.4
$$  

9. Visualisation : **3 graphiques côte à côte** (poids optimaux pour chaque méthode).  
10. Tracé de la **frontière efficiente** et comparaison visuelle des trois portefeuilles (Sharpe, Variance, Cible 8 %).

---

### 📈 Formule du ratio de Sharpe

\[
S = \frac{E


## 4. Résultats (26 octobre 2025)

| Portefeuille | Rendement attendu | Volatilité | Ratio de Sharpe |
|---------------|-------------------|-------------|------------------|
| **Max Sharpe** | **15,07 %** | **12,75 %** | **1,03** |
| Min Variance | 9,01 % | 8,49 % | 0,83 |
| Cible 8 % | 8,77 % | 9,05 % | 0,75 |

---

## 4. Résultats détaillés (26 octobre 2025)

| Portefeuille | Rendement attendu | Volatilité | Ratio de Sharpe |
|---------------|-------------------|-------------|------------------|
| **Max Sharpe** | **15,07 %** | **12,75 %** | **1,03** |
| **Min Variance** | 9,01 % | 8,49 % | 0,83 |
| **Cible 8 %** | 8,77 % | 9,05 % | 0,75 |

### Lecture analytique
Les trois portefeuilles illustrent des profils de risque distincts mais cohérents selon la théorie moderne du portefeuille :

- **Portefeuille Max Sharpe** → correspond à la solution la plus efficiente.  
  Il combine **SPY (40 %)** et **VTI (20 %)** pour capter la croissance des actions américaines,  
  tout en intégrant **GLD (40 %)** comme actif refuge.  
  => Allocation typique d’un **gérant équilibré** visant une performance ajustée du risque optimale.  

- **Portefeuille Min Variance** → cherche avant tout la **stabilité** du capital.  
  Fortement pondéré en **obligations (BND)** et en **or (GLD)**, il reflète une stratégie défensive,  
  adaptée à un environnement post-hausse des taux (2022–2023) où la duration redevient attractive.

- **Portefeuille Cible 8 %** → illustre une approche **pragmatique** :  
  viser un rendement raisonnable tout en limitant la volatilité.  
  L’équilibre entre actifs risqués et refuges permet d’obtenir une position **légèrement sous la frontière efficiente**, mais robuste.

> Ces configurations montrent que la **diversification inter-classe d’actifs** réduit le risque global sans compromettre le rendement.  
> Le portefeuille Max Sharpe se situe **au point tangent de la frontière efficiente**, là où la performance marginale par unité de risque est maximale.

### Lecture macro-financière
- **Ratio de Sharpe ≈ 1** → niveau cohérent avec les standards d’une gestion multi-actifs diversifiée.  
- **Absence de QQQ (technologique)** → choix prudent, reflétant une **rotation vers les valeurs de rendement et de qualité** dans un contexte de taux réels positifs.  
- **Surpondération de l’or (GLD)** → logique dans une phase d’incertitude macroéconomique et de tension géopolitique.  
- **Poids équilibrés actions/obligations/matières premières** → cohérence avec la gestion de risque d’un fonds mixte institutionnel.

> En synthèse, le **portefeuille Max Sharpe** illustre la démarche d’un **gérant actif** :  
> ajuster l’allocation en fonction du rapport rendement/risque attendu,  
> tout en intégrant les contraintes de marché (taux, inflation, corrélation inter-actifs).  
> Il représente une vision **équilibrée et rationnelle** de la gestion de portefeuille dans un contexte de normalisation monétaire.


## 5. Visualisations
<p align="center">
  <img src="weights_tripanel.png" width="720"/><br/>
  <em>Poids optimaux – Max Sharpe / Min Variance / Cible 8 %</em><br/><br/>
  <img src="efficient_frontier.png" width="520"/><br/>
  <em>Frontière efficiente et position des portefeuilles</em>
</p>

## 6. Utilisation

```bash
pip install yfinance pandas numpy scipy matplotlib
python portfolio_opt.py
