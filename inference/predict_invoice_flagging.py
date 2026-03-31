import os
import joblib
import pandas as pd

# Load paths relative to script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "predict_flag_invoice.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "models", "scaler.pkl")

def load_model(model_path: str = MODEL_PATH):
    with open(model_path, "rb") as f:
        model = joblib.load(f)
    return model

def predict_invoice_flag(input_data):
    """
    Predict invoice risk flag for new vendor invoices.

    Parameters
    ----------
    input_data : dict

    Returns
    -------
    pd.DataFrame with predicted flag
    """
    model = load_model()
    scaler = joblib.load(SCALER_PATH)

    input_df = pd.DataFrame(input_data)
    input_scaled = scaler.transform(input_df)

    input_df['Predicted_Flag'] = model.predict(input_scaled).round()
    return input_df

if __name__ == "__main__":
    # Example info run (Local testing)
    sample_data = {
        "invoice_quantity": [100, 200, 50],
        "invoice_dollars": [18500, 9000, 3000],
        "Freight": [200, 50, 20],
        "total_item_quantity": [100, 200, 50],
        "total_item_dollars": [18500, 9100, 3000] # Second one is different to trigger flag
    }
    prediction = predict_invoice_flag(sample_data)
    print(prediction)
