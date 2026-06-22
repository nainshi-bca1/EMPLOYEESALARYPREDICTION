import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
import joblib


# Load dataset
data = pd.read_csv("../dataset/employee_data.csv")


# Remove extra spaces from columns
data.columns = data.columns.str.strip()


print("Columns:", data.columns)



# Encode categorical columns

encoders = {}

for col in data.select_dtypes(include=["object", "string"]).columns:

    encoder = LabelEncoder()

    data[col] = encoder.fit_transform(data[col])

    encoders[col] = encoder



# Features and target

features = [
    "Age",
    "Experience",
    "Education",
    "Department",
    "JobRole",
    "Location"
]


X = data[features]

y = data["Salary"]



# Train test split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)



# Model

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)


model.fit(X_train, y_train)



# Save

joblib.dump(model, "model.pkl")

joblib.dump(encoders, "encoders.pkl")


print("Model trained successfully")