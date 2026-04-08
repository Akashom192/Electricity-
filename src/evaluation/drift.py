import numpy as np
from scipy.stats import ks_2samp
import pandas as pd

def detect_drift(new_data, reference_data):
    stat, p_value = ks_2samp(reference_data, new_data)
    return {'statistic': stat, 'p_value': p_value, 'drift_detected': p_value < 0.05}

if __name__ == '__main__':
    # Load real data (example using Consumption_Proxy_MU)
    df = pd.read_csv('data/processed/engineered_data_monthly.csv')
    df = df[df['Unit'] == 'GWh'].copy()
    reference_data = df['Consumption_Proxy_MU'].iloc[:int(len(df)*0.8)].values  # First 80%
    new_data = df['Consumption_Proxy_MU'].iloc[int(len(df)*0.8):].values       # Last 20%
    result = detect_drift(new_data, reference_data)
    print(result)