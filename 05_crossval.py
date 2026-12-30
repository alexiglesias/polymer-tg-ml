import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold, cross_val_score
from sklearn.model_selection import GroupKFold


data = pd.read_csv("data/features.csv")
X = data[["mass", "rings", "rot", "rot_frac", "hbd", "tpsa"]]
y = data["tg"]

model = RandomForestRegressor(n_estimators=200, random_state=42)
folds = KFold(n_splits=5, shuffle=True, random_state=42)

scores = -cross_val_score(
    model, X, y, cv=folds, scoring="neg_mean_absolute_error"
)
print("errores:", scores.round(1))
print("media:", scores.mean().round(1))
print("variacion:", scores.std().round(1))

family = pd.read_csv("data/tg.csv")["meta.polymer_class"]
group_scores = -cross_val_score(
    model, X, y, groups=family, cv=GroupKFold(n_splits=5),
    scoring="neg_mean_absolute_error"
)
print("errores por familia:", group_scores.round(1))
print("media:", group_scores.mean().round(1))
print("variacion:", group_scores.std().round(1))

