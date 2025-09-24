# code/models/train_model.py
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error
import joblib

def main():
    print("=== TRAIN START ===", flush=True)
    base = Path(__file__).resolve().parents[2]  # repo root
    data_path = base / "data" / "winequality-red.csv"
    model_path = base / "models" / "model.joblib"

    print(f"Base dir: {base}", flush=True)
    print(f"CSV path: {data_path} (exists={data_path.exists()})", flush=True)

    df = pd.read_csv(data_path, sep=";")
    print(f"Rows: {len(df)}  Cols: {list(df.columns)}", flush=True)

    X = df.drop(columns=["quality"])
    y = df["quality"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Training…", flush=True)
    model = RandomForestRegressor(n_estimators=100, random_state=42).fit(X_train, y_train)

    print("Evaluating…", flush=True)
    preds = model.predict(X_test)
    print("R2:", r2_score(y_test, preds), flush=True)
    print("MAE:", mean_absolute_error(y_test, preds), flush=True)

    print("Saving…", flush=True)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "feature_names": list(X.columns)}, model_path)
    print(f"Saved model to: {model_path.resolve()}", flush=True)
    print("=== TRAIN DONE ===", flush=True)

if __name__ == "__main__":
    main()