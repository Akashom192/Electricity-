import numpy as np
from sklearn.metrics import mean_squared_error

def track_performance(y_true, y_pred, model_name):
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    print(f"{model_name} RMSE: {rmse}")