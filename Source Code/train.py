import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

def train_and_save():
    print("Loading dataset...")
    df = pd.read_csv('dis_sym_dataset_norm.csv')

    # Features (X) are all symptom columns, Target (y) is the disease label
    X = df.drop('label_dis', axis=1)
    y = df['label_dis']

    print(f"Training model on {len(X.columns)} symptoms...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)

    # Save the model
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)

    # Save the feature names to ensure the order is identical during prediction
    with open('symptom_features.pkl', 'wb') as f:
        pickle.dump(list(X.columns), f)

    print("Success: 'model.pkl' and 'symptom_features.pkl' are ready.")

if __name__ == "__main__":
    train_and_save()