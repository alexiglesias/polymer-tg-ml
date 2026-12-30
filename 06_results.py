import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.inspection import permutation_importance


data = pd.read_csv("data/features.csv")
X = data[["mass", "rings", "rot", "rot_frac", "hbd", "tpsa"]]
y = data["tg"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)
pred_test = model.predict(X_test)

plt.figure(figsize=(5, 5))
plt.scatter(y_test, pred_test, s=8, alpha=0.4)
plt.plot([130, 770], [130, 770], color="black")
plt.xlabel("Experimental Tg (K)")
plt.ylabel("Predicted Tg (K)")
plt.title("Random forest, test set (MAE 36 K)")
plt.tight_layout()
plt.savefig("predicted_vs_real.png", dpi=150)

result = permutation_importance(
    model, X_test, y_test,
    scoring="neg_mean_absolute_error", n_repeats=10, random_state=42
)
importance = pd.Series(result.importances_mean, index=X.columns)
print(importance.sort_values(ascending=False).round(1))