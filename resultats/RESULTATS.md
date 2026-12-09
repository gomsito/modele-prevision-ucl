# Résultats

Généré le 09/12/2026 par `evaluer.py` sur 63 matchs joués.

| Série | Brier (↓) | RPS (↓) | Log-loss (↓) | Brier skill vs 1/3 |
|---|---|---|---|---|
| Modèle | 0.4590 | 0.1592 | 0.8016 | +31.1% |
| Marché | 0.4562 | 0.1581 | 0.7973 | +31.6% |
| Uniforme (1/3 partout) | 0.6667 | 0.2487 | 1.0986 | 0 |

**Modèle − marché (Brier)** : +0.0028, IC 95 % bootstrap [+0.0010 ; +0.0051].

**Modèle − marché (RPS)** : +0.0012, IC 95 % bootstrap [+0.0004 ; +0.0021].

Négatif = le modèle fait mieux que le marché. Si l'intervalle contient 0, la différence n'est pas significative.

## Choix principal

- Tous les matchs : 71% de bons choix (63 matchs)
- Matchs retenus (P ≥ 55 %) : 74% (35 matchs)

## Calibration

![Calibration](calibration.svg)

| Proba prévue (moy.) | Fréquence observée | N |
|---|---|---|
| 0.13 | 0.12 | 56 |
| 0.27 | 0.17 | 75 |
| 0.50 | 0.77 | 30 |
| 0.69 | 0.63 | 19 |
| 0.86 | 0.89 | 9 |

Avec 63 matchs (189 probabilités), la calibration reste très bruitée : à lire à partir de ~100 matchs.

## Marché seul, toutes journées

Les journées J2 et J3 n'ont pas été archivées avant les matchs. Leurs cotes de clôture ont été relevées après coup (`marche_cloture_J2-J3.csv`) : elles mesurent le marché, jamais le modèle, et n'entrent pas dans la comparaison ci-dessus.

- 99 matchs (63 de la J1 + 36 des J2-J3)
- Brier marché : 0.4756 (uniforme : 0.6667, skill +28.7%)
- Log-loss marché : 0.8279
- Favori du marché gagnant : 68%

| Proba marché (moy.) | Fréquence observée | N |
|---|---|---|
| 0.13 | 0.13 | 91 |
| 0.27 | 0.19 | 116 |
| 0.50 | 0.73 | 45 |
| 0.70 | 0.67 | 33 |
| 0.85 | 0.83 | 12 |
