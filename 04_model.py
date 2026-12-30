import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.ensemble import RandomForestRegressor

data = pd.read_csv("data/features.csv")
X = data[["mass", "rings", "rot", "rot_frac", "hbd", "tpsa"]]
y = data["tg"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(X_train.shape, X_test.shape)

mean_tg = y_train.mean()
baseline = [mean_tg] * len(y_test)
print("error base:", mean_absolute_error(y_test, baseline))

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

pred_train = model.predict(X_train)
pred_test = model.predict(X_test)

print("error entrenamiento:", mean_absolute_error(y_train, pred_train))
print("error prueba:", mean_absolute_error(y_test, pred_test))