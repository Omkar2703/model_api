import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.datasets import fetch_california_housing
import joblib

housing = fetch_california_housing()

df = pd.DataFrame(housing.data, columns=housing.feature_names)
df['PRICE'] = housing.target

X = df[['AveRooms', 'MedInc']]
y = df['PRICE']

print("California housing data loaded and prepared.")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print("Model trained.")
print(f"Test Score (R-squared): {model.score(X_test, y_test):.2f}")

#Let's save the model
joblib.dump(model, 'model.joblib')
print("Model saved as 'model.joblib'")