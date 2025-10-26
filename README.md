# Optimisation de Portefeuille en Python – Frontière efficiente & portefeuilles classiques
Application de la théorie moderne du portefeuille en Python (Modern Portfolio Theory) : comparaison des portefeuilles à variance minimale, rendement cible (8 %) et ratio de Sharpe maximal sur 5 ETFs (`SPY`, `QQQ`, `VTI`, `BND`, `GLD`). Visualisation de la frontière efficiente.

## 1. Objectif du projet
- Illustrer le raisonnement **rendement/risque** à travers un cas réel.
- Mettre en pratique l’**allocation d’actifs** via Python.
- Générer des visualisations claires (poids optimaux, frontière efficiente).

---

## 2. Univers d’investissement
| ETF | Type d’actif | Rôle dans le portefeuille |
|------|---------------|---------------------------|
| **SPY** | Actions US large-cap | Représente le marché actions global |
| **QQQ** | Actions technologiques | Croissance / innovation |
| **VTI** | Marché actions US total | Diversification large |
| **BND** | Obligations US | Stabilité, réduction du risque |
| **GLD** | Or | Couverture contre l’inflation / actif défensif |

Données téléchargées depuis **Yahoo Finance** (`yfinance`), sur les **5 dernières années**.

---

## 3. Méthodologie (correspond aux étapes du code)
1. Téléchargement des prix journaliers via `yfinance`.  
2. Calcul des **rendements logarithmiques quotidiens**.  
3. Annualisation des moyennes et de la matrice de covariance.  
4. Définition des fonctions de portefeuille : rendement attendu, volatilité, ratio de Sharpe.  
5. Contraintes :  
   - Somme des poids = 1  
   - Bornes 0–40% (portefeuille long-only)  
6. Optimisation 1️⃣ : **Maximisation du ratio de Sharpe**.  
7. Optimisation 2️⃣ : **Variance minimale**.  
8. Optimisation 3️⃣ : **Rendement cible (8%)**, minimisation du risque.  
9. Visualisation : **3 graphiques côte à côte** (poids optimaux).  
10. Tracé de la **frontière efficiente** et comparaison des 3 portefeuilles.

---
## 4. Résultats (26 octobre 2025)

| Portefeuille | Rendement attendu | Volatilité | Ratio de Sharpe |
|---------------|-------------------|-------------|------------------|
| **Max Sharpe** | **15,07 %** | **12,75 %** | **1,03** |
| Min Variance | 9,01 % | 8,49 % | 0,83 |
| Cible 8 % | 8,77 % | 9,05 % | 0,75 |

> Le portefeuille **Max Sharpe** représente la meilleure performance ajustée du risque, avec une allocation 40 % SPY, 40 % GLD et 20 % VTI.  
> Ce résultat illustre une gestion multi-actifs équilibrée entre actions, obligations et matières premières, conforme à la logique de diversification prônée dans la gestion d’actifs institutionnelle.

---

## 5. Visualisations
<p align="center">
  <img src="weights_tripanel.png" width="720"/><br/>
  <em>Poids optimaux – Max Sharpe / Min Variance / Cible 8 %</em><br/><br/>
  <img src="efficient_frontier.png" width="520"/><br/>
  <em>Frontière efficiente et position des portefeuilles</em>
</p>

---

## 6. Utilisation

```bash
pip install yfinance pandas numpy scipy matplotlib
python portfolio_opt.py
