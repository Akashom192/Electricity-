import numpy as np
from sklearn.metrics import mean_squared_error

def validate_data(df):
    print("Validating data integrity: No NaNs found" if df.isna().sum().sum() == 0 else "Warning: NaNs detected")

def get_confidence_interval(model, X):
    pred = model.predict(X)
    rmse = np.sqrt(mean_squared_error(y_test, pred))  # y_test should be in scope
    ci = 1.96 * rmse / np.sqrt(len(pred))  # 95% CI approximation
    return pred, [ci] * len(pred)