# Résultats

Généré le 10/12/2026 par `evaluer.py` sur 72 matchs joués.

| Série | Brier (↓) | RPS (↓) | Log-loss (↓) | Brier skill vs 1/3 |
|---|---|---|---|---|
| Modèle | 0.4957 | 0.1720 | 0.8548 | +25.6% |
| Marché | 0.4933 | 0.1710 | 0.8511 | +26.0% |
| Uniforme (1/3 partout) | 0.6667 | 0.2454 | 1.0986 | 0 |

**Modèle − marché (Brier)** : +0.0025, IC 95 % bootstrap [+0.0008 ; +0.0044].

**Modèle − marché (RPS)** : +0.0010, IC 95 % bootstrap [+0.0003 ; +0.0018].

Négatif = le modèle fait mieux que le marché. Si l'intervalle contient 0, la différence n'est pas significative.

## Choix principal

- Tous les matchs : 65% de bons choix (72 matchs)
- Matchs retenus (P ≥ 55 %) : 73% (37 matchs)

## Calibration

![Calibration](calibration.svg)

| Proba prévue (moy.) | Fréquence observée | N |
|---|---|---|
| 0.13 | 0.14 | 58 |
| 0.27 | 0.21 | 94 |
| 0.50 | 0.69 | 35 |
| 0.69 | 0.60 | 20 |
| 0.86 | 0.89 | 9 |

Avec 72 matchs (216 probabilités), la calibration reste très bruitée : à lire à partir de ~100 matchs.

## Marché seul, toutes journées

Les journées J2 et J3 n'ont pas été archivées avant les matchs. Leurs cotes de clôture ont été relevées après coup (`marche_cloture_J2-J3.csv`) : elles mesurent le marché, jamais le modèle, et n'entrent pas dans la comparaison ci-dessus.

- 108 matchs (72 de la J1 + 36 des J2-J3)
- Brier marché : 0.4987 (uniforme : 0.6667, skill +25.2%)
- Log-loss marché : 0.8612
- Favori du marché gagnant : 64%

| Proba marché (moy.) | Fréquence observée | N |
|---|---|---|
| 0.13 | 0.14 | 93 |
| 0.27 | 0.21 | 135 |
| 0.50 | 0.68 | 50 |
| 0.70 | 0.65 | 34 |
| 0.85 | 0.83 | 12 |
