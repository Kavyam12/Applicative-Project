import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, VotingClassifier

def load_data(path="heart.csv"):
    try:
        df = pd.read_csv(path)
        print("Dataset loaded successfully.")
        return df
    except FileNotFoundError:
        raise FileNotFoundError("heart.csv not found. Keep it in the same folder.")

def preprocess_data(df):
    # Remove duplicates
    df = df.drop_duplicates()

    X = df.drop("target", axis=1)
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("Preprocessing complete.")
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler

def train_model(X_train, y_train):
    clf1 = LogisticRegression(random_state=42)
    clf2 = RandomForestClassifier(n_estimators=100, random_state=42)
    clf3 = GradientBoostingClassifier(random_state=42)

    model = VotingClassifier(
        estimators=[
            ("lr", clf1),
            ("rf", clf2),
            ("gb", clf3)
        ],
        voting="soft"
    )

    print("Training model...")
    model.fit(X_train, y_train)
    print("Training complete.")

    return model

def save_model(model, scaler):
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)

    with open("scaler.pkl", "wb") as f:
        pickle.dump(scaler, f)

    print("Model and scaler saved successfully.")

def main():
    df = load_data("heart.csv")
    X_train, X_test, y_train, y_test, scaler = preprocess_data(df)
    model = train_model(X_train, y_train)
    save_model(model, scaler)
    

if __name__ == "__main__":
    main()