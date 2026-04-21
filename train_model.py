import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = {
    "loan": [10, 20, 30, 40, 50],
    "profit": [5, 10, 15, 20, 25],
    "retail": [30, 40, 50, 60, 70],
    "casa": [20, 30, 40, 50, 60],
    "cost": [50, 55, 60, 65, 70],
    "npa": [2, 3, 4, 5, 6]
}

df = pd.DataFrame(data)

X = df[["loan", "profit", "retail", "casa", "cost"]]
y = df["npa"]

model = LinearRegression()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))

print("MODEL CREATED")