# Findings

## Headline numbers
- **Overall survival rate:** 38.38%
- **By sex:** 74.2% female vs 18.9% male
- **By class:** 62.9% (1st) · 47.3% (2nd) · 24.2% (3rd)
- **By age band:** children (0–12) survived at ~58%; seniors (60+) at ~27%

## Statistically significant relationships (all p < 0.001)
- **Sex → Survived** — the single strongest predictor. χ² = 260.7.
- **Pclass → Survived** — clear socioeconomic gradient. χ² = 102.9.
- **Embarked → Survived** — port C (Cherbourg) has higher survival, largely because more 1st-class passengers boarded there.
- **Fare** — survivors paid a notably higher mean fare (48.4 vs 22.1).

## Practical takeaways
1. Any predictive model must include Sex and Pclass; they dominate the signal.
2. Fare and Pclass are collinear — using both without regularization risks overfitting.
3. `Title` captures information not fully expressed by Sex + Age (e.g. "Master" isolates young boys).
4. `FamilySize` shows a U-shape: solo travelers and very large families both survived less than mid-sized groups.
