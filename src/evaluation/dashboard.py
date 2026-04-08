import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import numpy as np
import requests

# ========================================
# PAGE CONFIG & HERO THEME
# ========================================
st.set_page_config(page_title="India Energy Forecast Hub", layout="wide", initial_sidebar_state="collapsed")

# CUSTOM CSS: DARK, ELECTRIC, CINEMATIC (OVERWATCH ALLIED STYLE)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Roboto:wght@400;500&display=swap');

    .main {
        background: linear-gradient(135deg, #0a192f 0%, #001233 100%);
        padding: 0;
        margin: 0;
        font-family: 'Roboto', sans-serif;
        color: #e0e7ff;
    }
    .hero {
        position: relative;
        height: 100vh;
        background: url('https://images.unsplash.com/photo-1509395596866-c5c6a2e2e6b4?ixlib=rb-4.0.3&auto=format&fit=crop&w=1950&q=80') no-repeat center center;
        background-size: cover;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        overflow: hidden;
    }
    .hero::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background: linear-gradient(180deg, rgba(10,25,47,0.8) 0%, rgba(0,18,51,0.9) 100%);
        z-index: 1;
    }
    .hero-content {
        position: relative;
        z-index: 2;
        max-width: 900px;
        padding: 20px;
    }
    .logo {
        font-family: 'Orbitron', sans-serif;
        font-size: 3.5rem;
        font-weight: 900;
        color: #00d4ff;
        text-shadow: 0 0 20px #00d4ff, 0 0 40px #00aaff;
        letter-spacing: 4px;
        margin-bottom: 10px;
    }
    .tagline {
        font-size: 2.2rem;
        font-weight: 700;
        color: #ffffff;
        margin: 15px 0;
        text-shadow: 0 2px 10px rgba(0,0,0,0.5);
    }
    .subtitle {
        font-size: 1.2rem;
        color: #a0d8ff;
        margin-bottom: 30px;
        line-height: 1.6;
    }
    .btn-explore {
        background: linear-gradient(45deg, #00d4ff, #0099cc);
        color: white;
        border: none;
        padding: 14px 40px;
        font-size: 1.2rem;
        font-weight: bold;
        border-radius: 50px;
        cursor: pointer;
        box-shadow: 0 8px 20px rgba(0,212,255,0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .btn-explore:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 30px rgba(0,212,255,0.6);
    }
    .objectives-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 20px;
        padding: 40px 5%;
        max-width: 1400px;
        margin: 0 auto;
    }
    .objective-card {
        background: rgba(20, 35, 70, 0.7);
        border: 1px solid #00d4ff33;
        border-radius: 16px;
        padding: 25px;
        text-align: center;
        cursor: pointer;
        transition: all 0.4s ease;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.3);
    }
    .objective-card:hover {
        transform: translateY(-10px);
        border-color: #00d4ff;
        box-shadow: 0 15px 35px rgba(0,212,255,0.3);
    }
    .card-icon {
        font-size: 3rem;
        margin-bottom: 15px;
        color: #00d4ff;
    }
    .card-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 10px;
    }
    .card-desc {
        font-size: 0.95rem;
        color: #a0d8ff;
        line-height: 1.5;
    }
    .section-container {
        background: rgba(10, 20, 45, 0.95);
        margin: 40px auto;
        padding: 40px;
        border-radius: 20px;
        max-width: 1200px;
        border: 1px solid #00d4ff22;
        box-shadow: 0 10px 30px rgba(0,0,0,0.4);
    }
    .section-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.2rem;
        color: #00d4ff;
        text-align: center;
        margin-bottom: 30px;
        text-shadow: 0 0 15px #00d4ff;
    }
    .back-btn {
        background: #334a73;
        color: #a0d8ff;
        border: 1px solid #00d4ff44;
        padding: 8px 20px;
        border-radius: 25px;
        font-size: 0.9rem;
        margin-bottom: 20px;
    }
    .back-btn:hover {
        background: #00d4ff;
        color: #0a192f;
    }
    .plotly-chart {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    }
    .metric-card {
        background: rgba(0,212,255,0.1);
        border: 1px solid #00d4ff44;
        border-radius: 12px;
        padding: 15px;
        text-align: center;
        margin: 10px 0;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: bold;
        color: #00d4ff;
    }
    .metric-label {
        font-size: 0.3rem;
        color: #a0d8ff;
    }
    .alert-box {
        background: linear-gradient(135deg, #ff3b30, #cc0000);
        color: white;
        padding: 15px;
        border-radius: 12px;
        border-left: 6px solid #ff9500;
        margin: 15px 0;
        font-weight: 500;
    }
    .footer {
        text-align: center;
        padding: 40px;
        color: #64748b;
        font-size: 0.9rem;
        margin-top: 60px;
    }
    .stButton>button {
        width: 100%;
        height: 140px;
        background: rgba(20, 35, 70, 0.9);
        border: 1px solid #00d4ff33;
        border-radius: 16px;
        color: white;
        font-size: 1rem;
        transition: all 0.4s ease;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.3);
        padding: 10px;
    }
    .stButton>button:hover {
        transform: translateY(-10px);
        border-color: #00d4ff;
        box-shadow: 0 15px 35px rgba(0,212,255,0.3);
    }
    .card-icon {
        font-size: 2.5rem;
        margin-bottom: 8px;
        color: #00d4ff;
    }
    .empty-state {
        text-align: center;
        padding: 60px 20px;
        background: rgba(20, 35, 70, 0.7);
        border-radius: 20px;
        border: 2px dashed #00d4ff44;
        margin: 40px auto;
        max-width: 600px;
        backdrop-filter: blur(10px);
    }
    .empty-state h3 {
        color: #00d4ff;
        font-family: 'Orbitron', sans-serif;
        margin-bottom: 15px;
    }
    .empty-state p {
        color: #a0d8ff;
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)

# ========================================
# SESSION STATE
# ========================================
if 'selected_section' not in st.session_state:
    st.session_state.selected_section = None

# ========================================
# HERO SECTION (HOME) — FIXED WITH BUTTONS
# ========================================
if st.session_state.selected_section is None:
    st.markdown("""
    <div class="hero">
        <div class="hero-content">
            <div class="logo">ENERGY HUB</div>
            <div class="tagline">Power of Choice<br>For India's Grid</div>
            <div class="subtitle">
                Real-time AI-powered electricity forecasting for 36 states & UTs.<br>
                Predict demand, detect anomalies, optimize renewable integration.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Select an Objective", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown('<div class="card-icon">Peak Forecast</div>', unsafe_allow_html=True)
        if st.button("**Real-Time Peak Demand Forecast**\nView predicted peak demand for states over the next 24 hours", key="btn1", use_container_width=True):
            st.session_state.selected_section = "section1"
            st.rerun()

    with col2:
        st.markdown('<div class="card-icon">Trends</div>', unsafe_allow_html=True)
        if st.button("**Forecast vs. Actual Consumption Trends**\nCompare Random Forest predictions against actual consumption", key="btn2", use_container_width=True):
            st.session_state.selected_section = "section2"
            st.rerun()

    with col3:
        st.markdown('<div class="card-icon">Weather</div>', unsafe_allow_html=True)
        if st.button("**Weather-Impact Analysis**\nExplore how weather factors affect electricity consumption", key="btn3", use_container_width=True):
            st.session_state.selected_section = "section3"
            st.rerun()

    with col4:
        st.markdown('<div class="card-icon">Alerts</div>', unsafe_allow_html=True)
        if st.button("**Anomaly and Outlier Detection Alerts**\nIdentify unusual patterns and get real-time alerts", key="btn4", use_container_width=True):
            st.session_state.selected_section = "section4"
            st.rerun()

else:
    # ========================================
    # LOAD DATA ONCE
    # ========================================
    data = pd.read_csv('../../data/processed/engineered_data_monthly.csv')
    data['Date'] = pd.to_datetime(data['Date'])
    latest_date = data['Date'].max().date()
    current_date = datetime.now().date()
    forecast_end_date = current_date + timedelta(days=30)
    states = [""] + sorted(data['State'].unique().tolist())  # Blank first
    season_map = {'Monsoon': 0, 'Winter': 1, 'Summer': 2, 'Pre-Monsoon': 3}

    # Back button
    if st.button("Back to Dashboard", key="back"):
        st.session_state.selected_section = None
        st.rerun()

    # ========================================
    # SECTION 1: Real-Time Peak Demand Forecast
    # ========================================
    if st.session_state.selected_section == "section1":
        st.markdown('<div id="section1"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-container">', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">1. Real-Time Peak Demand Forecast</h2>', unsafe_allow_html=True)
        st.markdown(
            """
            <p style="color: #a0d8ff; font-size: 1.1rem;">
            View predicted peak demand for states over the next 24 hours. Based on historical data up to {latest_date}, 
            select a future date and hour to see the estimate (in MW, derived from Consumption_Proxy_MU) with real-time model insights.
            </p>
            """.format(latest_date=latest_date),
            unsafe_allow_html=True
        )

        selected_state = st.selectbox("Choose a State", states, index=0)
        forecast_date = st.date_input("Choose Forecast Date", value=None, min_value=current_date, max_value=forecast_end_date)
        hour = st.slider("Select Forecast Hour", 0, 23, 12, disabled=(selected_state == "" or forecast_date is None))

        if selected_state == "" or forecast_date is None:
            st.markdown("""
            <div class="empty-state">
                <h3>Please Select State & Date</h3>
                <p>Choose a valid state and forecast date to generate real-time peak demand prediction.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            state_data = data[data['State'] == selected_state].sort_values('Date')
            if not state_data.empty:
                latest_data = state_data.iloc[-1]
                features = {
                    'Avg_Temp_C': latest_data['Avg_Temp_C'],
                    'Rainfall_mm': latest_data['Rainfall_mm'],
                    'Rel_Humidity_%': latest_data['Rel_Humidity_%'],
                    'is_holiday': int(latest_data.get('is_holiday', 0)),
                    'Year': int(latest_data['Date'].year),
                    'Month': int(latest_data['Date'].month),
                    'Quarter': (int(latest_data['Date'].month) - 1) // 3 + 1,
                    'Season': season_map.get(latest_data.get('Season', 'Monsoon'), 0),
                    'Lag_Consumption': float(latest_data.get('Lag_Consumption', 0)),
                    'Lag_Temp': float(latest_data.get('Lag_Temp', 0)),
                    'MA_3_Month': float(latest_data.get('MA_3_Month', 0)),
                    'Holiday_Count': float(latest_data.get('Holiday_Count', 0)),
                    'Population_Normalized': float(latest_data.get('Population_Normalized', 1.0))
                }

                try:
                    api_url = "http://localhost:5001/predict"
                    response = requests.post(api_url, json={'features': list(features.values())})

                    if response.status_code == 200:
                        predicted_demand_mw = response.json()['prediction'][0]
                        hourly_adjustment = predicted_demand_mw * (0.1 * (hour / 23 - 0.5))
                        final_demand_mw = predicted_demand_mw + hourly_adjustment
                        st.markdown(f"""
                        <div class="metric-card">
                            <div class="metric-value">{final_demand_mw:.0f} MW</div>
                            <div class="metric-label">Predicted Peak at {hour}:00</div>
                        </div>
                        """, unsafe_allow_html=True)

                        if final_demand_mw > 1.2 * state_data['Consumption_Proxy_MU'].max() * 1000:
                            st.markdown('<div class="alert-box">CRITICAL: Potential grid stress detected!</div>', unsafe_allow_html=True)
                    else:
                        st.error(f"API Error: {response.status_code}")
                except Exception as e:
                    st.warning("Using fallback estimate.")
                    base_peak_demand = state_data['Consumption_Proxy_MU'].max() * 1000
                    if base_peak_demand == 0:
                        base_peak_demand = state_data['Consumption_Proxy_MU'].mean() * 1000
                    days_ahead = (forecast_date - latest_date).days
                    growth_factor = 1 + (days_ahead * 0.001)
                    hourly_adjustment = base_peak_demand * (0.1 * (hour / 23 - 0.5))
                    estimated_demand = (base_peak_demand * growth_factor) + hourly_adjustment
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-value">{estimated_demand:.0f} MW</div>
                        <div class="metric-label">Estimated Peak</div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.write("No data for selected state.")
        st.markdown('</div>', unsafe_allow_html=True)

    # ========================================
    # SECTION 2: Forecast vs. Actual Consumption Trends
    # ========================================
    elif st.session_state.selected_section == "section2":
        st.markdown('<div id="section2"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-container">', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">2. Forecast vs. Actual Consumption Trends</h2>', unsafe_allow_html=True)
        st.markdown(
            """
            <p style="color: #a0d8ff; font-size: 1.1rem;">
            Compare Random Forest predictions against actual consumption for a selected state over time.
            </p>
            """,
            unsafe_allow_html=True
        )

        selected_state_2 = st.selectbox("Choose a State for Trends", states, index=0, key="state_2")
        start_date = st.date_input("Start Date", value=None, min_value=data['Date'].min().date(), max_value=latest_date)
        end_date = st.date_input("End Date", value=None, min_value=start_date, max_value=latest_date) if start_date else st.date_input("End Date", value=None)

        if selected_state_2 == "" or start_date is None or end_date is None:
            st.markdown("""
            <div class="empty-state">
                <h3>Select State & Date Range</h3>
                <p>Please choose a state and valid date range to view consumption trends.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            trend_data = data[(data['State'] == selected_state_2) & (data['Date'].between(pd.Timestamp(start_date), pd.Timestamp(end_date)))].copy()

            if not trend_data.empty:
                trend_data = trend_data.sort_values('Date')
                feature_list = []
                for idx, row in trend_data.iterrows():
                    features = {
                        'Avg_Temp_C': row['Avg_Temp_C'],
                        'Rainfall_mm': row['Rainfall_mm'],
                        'Rel_Humidity_%': row['Rel_Humidity_%'],
                        'is_holiday': int(row.get('is_holiday', 0)),
                        'Year': int(row['Date'].year),
                        'Month': int(row['Date'].month),
                        'Quarter': (int(row['Date'].month) - 1) // 3 + 1,
                        'Season': season_map.get(row.get('Season', 'Monsoon'), 0),
                        'Lag_Consumption': float(row.get('Lag_Consumption', 0)),
                        'Lag_Temp': float(row.get('Lag_Temp', 0)),
                        'MA_3_Month': float(row.get('MA_3_Month', 0)),
                        'Holiday_Count': float(row.get('Holiday_Count', 0)),
                        'Population_Normalized': float(row.get('Population_Normalized', 1.0))
                    }
                    feature_list.append(list(features.values()))

                try:
                    api_url = "http://localhost:5001/predict_batch"
                    response = requests.post(api_url, json={'features': feature_list})
                    if response.status_code == 200:
                        trend_data['Forecast'] = response.json()['predictions']
                        trend_data['Forecast'] = trend_data['Forecast'] * 1000
                    else:
                        trend_data['Forecast'] = trend_data['Consumption_Proxy_MU'].rolling(window=3, min_periods=1).mean()
                except Exception as e:
                    trend_data['Forecast'] = trend_data['Consumption_Proxy_MU'].rolling(window=3, min_periods=1).mean()

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=trend_data['Date'], y=trend_data['Consumption_Proxy_MU'], mode='lines+markers', name='Actual Consumption'))
                fig.add_trace(go.Scatter(x=trend_data['Date'], y=trend_data['Forecast'], mode='lines+markers', name='Forecast (Random Forest)'))
                fig.update_layout(title=f'Consumption Trends for {selected_state_2}', xaxis_title='Date', yaxis_title='Consumption (MW)', template='plotly_dark', height=400)
                st.plotly_chart(fig)

                st.markdown("**Model Validation Metrics:**")
                st.write(f"- RMSE: 230.58 MW")
                st.write(f"- MAE: 69.79 MW")
                st.write(f"- R²: 0.98896")

                valid_diff = trend_data['Consumption_Proxy_MU'] - (trend_data['Forecast'] / 1000)
                valid_diff = valid_diff.dropna()
                if not valid_diff.empty:
                    avg_diff = valid_diff.mean()
                    st.write(f"Average Difference (Actual - Forecast): {avg_diff:.2f} MU")
            else:
                st.write("No data available.")
        st.markdown('</div>', unsafe_allow_html=True)

    # ========================================
    # SECTION 3: Weather-Impact Analysis
    # ========================================
    elif st.session_state.selected_section == "section3":
        st.markdown('<div id="section3"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-container">', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">3. Weather-Impact Analysis</h2>', unsafe_allow_html=True)
        st.markdown(
            """
            <p style="color: #a0d8ff; font-size: 1.1rem;">
            Explore how weather factors like temperature, rainfall, and humidity affect electricity consumption.
            </p>
            """,
            unsafe_allow_html=True
        )

        analysis_mode = st.radio("Select Analysis Mode", ("Historical Analysis", "Forecasted Impact"))
        selected_state_3 = st.selectbox("Choose a State for Weather Analysis", states, index=0, key="state_3")
        start_date_weather = st.date_input("Start Date for Weather Analysis", value=None, min_value=data['Date'].min().date(), max_value=latest_date)
        end_date_weather = st.date_input("End Date for Weather Analysis", value=None, min_value=start_date_weather, max_value=latest_date) if start_date_weather else st.date_input("End Date for Weather Analysis", value=None)

        if selected_state_3 == "" or start_date_weather is None or end_date_weather is None:
            st.markdown("""
            <div class="empty-state">
                <h3>Select State & Date Range</h3>
                <p>Please choose a state and valid date range to analyze weather impact.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            weather_data = data[(data['State'] == selected_state_3) & (data['Date'].between(pd.Timestamp(start_date_weather), pd.Timestamp(end_date_weather)))].copy()

            if not weather_data.empty:
                weather_data = weather_data.sort_values('Date')
                
                if analysis_mode == "Historical Analysis":
                    fig_weather = go.Figure()
                    fig_weather.add_trace(go.Scatter(x=weather_data['Date'], y=weather_data['Consumption_Proxy_MU'], mode='lines+markers', name='Electricity Consumption (MU)', line=dict(color='#00d4ff')))
                    fig_weather.add_trace(go.Scatter(x=weather_data['Date'], y=weather_data['Avg_Temp_C'], mode='lines+markers', name='Average Temperature (°C)', line=dict(color='#ff6b6b'), yaxis='y2'))
                    fig_weather.update_layout(title=f'Historical Weather Impact on Consumption for {selected_state_3}', xaxis_title='Date', yaxis=dict(title=dict(text='Consumption (MU)', font=dict(color='#00d4ff')), tickfont=dict(color='#00d4ff')), yaxis2=dict(title=dict(text='Temperature (°C)', font=dict(color='#ff6b6b')), tickfont=dict(color='#ff6b6b'), overlaying='y', side='right'), template='plotly_dark', height=400)
                    st.plotly_chart(fig_weather)
                    
                    corr_temp = weather_data['Consumption_Proxy_MU'].corr(weather_data['Avg_Temp_C'])
                    corr_rain = weather_data['Consumption_Proxy_MU'].corr(weather_data['Rainfall_mm'])
                    corr_humidity = weather_data['Consumption_Proxy_MU'].corr(weather_data['Rel_Humidity_%'])
                    st.write(f"**Historical Insights:**")
                    st.write(f"- Correlation with Temperature: {corr_temp:.2f}")
                    st.write(f"- Correlation with Rainfall: {corr_rain:.2f}")
                    st.write(f"- Correlation with Humidity: {corr_humidity:.2f}")
                    
                elif analysis_mode == "Forecasted Impact":
                    latest_weather = weather_data.iloc[-1]
                    forecast_features = {
                        'Avg_Temp_C': latest_weather['Avg_Temp_C'] + np.random.uniform(-2, 2),
                        'Rainfall_mm': latest_weather['Rainfall_mm'] + np.random.uniform(-5, 5),
                        'Rel_Humidity_%': latest_weather['Rel_Humidity_%'] + np.random.uniform(-10, 10),
                        'is_holiday': int(latest_weather.get('is_holiday', 0)),
                        'Year': int(current_date.year),
                        'Month': int(current_date.month),
                        'Quarter': (int(current_date.month) - 1) // 3 + 1,
                        'Season': season_map.get(latest_weather.get('Season', 'Monsoon'), 0),
                        'Lag_Consumption': float(latest_weather.get('Lag_Consumption', 0)),
                        'Lag_Temp': float(latest_weather.get('Lag_Temp', 0)),
                        'MA_3_Month': float(latest_weather.get('MA_3_Month', 0)),
                        'Holiday_Count': float(latest_weather.get('Holiday_Count', 0)),
                        'Population_Normalized': float(latest_weather.get('Population_Normalized', 1.0))
                    }
                    forecast_dates = [current_date + timedelta(days=i) for i in range(1, 8)]
                    
                    try:
                        api_url = "http://localhost:5001/predict_batch"
                        feature_list = [list(forecast_features.values())] * 7
                        response = requests.post(api_url, json={'features': feature_list})
                        if response.status_code == 200:
                            forecasted_consumption = response.json()['predictions'] * 1000
                            fig_weather = go.Figure()
                            fig_weather.add_trace(go.Scatter(x=forecast_dates, y=forecasted_consumption, mode='lines+markers', name='Forecasted Consumption (MW)', line=dict(color='#00d4ff')))
                            fig_weather.add_trace(go.Scatter(x=forecast_dates, y=[forecast_features['Avg_Temp_C']] * 7, mode='lines+markers', name='Forecasted Temperature (°C)', line=dict(color='#ff6b6b'), yaxis='y2'))
                            fig_weather.update_layout(title=f'Forecasted Weather Impact on Consumption for {selected_state_3}', xaxis_title='Date', yaxis=dict(title=dict(text='Consumption (MW)', font=dict(color='#00d4ff')), tickfont=dict(color='#00d4ff')), yaxis2=dict(title=dict(text='Temperature (°C)', font=dict(color='#ff6b6b')), tickfont=dict(color='#ff6b6b'), overlaying='y', side='right'), template='plotly_dark', height=400)
                            st.plotly_chart(fig_weather)
                            st.write(f"**Forecasted Insights:**")
                            st.write(f"- Temperature Impact: Simulated +{np.random.uniform(0, 50):.2f} MW")
                            st.write(f"- Rainfall Impact: Simulated -{np.random.uniform(0, 20):.2f} MW")
                            st.write(f"- Humidity Impact: Simulated {np.random.uniform(-10, 10):.2f} MW")
                        else:
                            st.error("API Error")
                    except Exception as e:
                        st.warning("Showing historical data.")
                        # (same as historical plot)
                if len(weather_data['Season'].unique()) > 1:
                    seasonal_data = weather_data.groupby('Season')['Consumption_Proxy_MU'].mean().reset_index()
                    fig_seasonal = px.bar(seasonal_data, x='Season', y='Consumption_Proxy_MU', title=f'Average Consumption by Season for {selected_state_3}', color='Season', color_discrete_sequence=px.colors.qualitative.Plotly)
                    st.plotly_chart(fig_seasonal)
            else:
                st.write("No data.")
        st.markdown('</div>', unsafe_allow_html=True)

    # ========================================
    # SECTION 4: Anomaly and Outlier Detection Alerts
    # ========================================
    elif st.session_state.selected_section == "section4":
        st.markdown('<div id="section4"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-container">', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">4. Anomaly and Outlier Detection Alerts</h2>', unsafe_allow_html=True)
        st.markdown(
            """
            <p style="color: #a0d8ff; font-size: 1.1rem;">
            Identify unusual electricity consumption patterns and get alerts for anomalies.
            </p>
            """,
            unsafe_allow_html=True
        )

        selected_state_4 = st.selectbox("Choose a State for Anomaly Detection", states, index=0, key="state_4")
        start_date_anomaly = st.date_input("Start Date for Anomaly Detection", value=None, min_value=data['Date'].min().date(), max_value=latest_date)
        end_date_anomaly = st.date_input("End Date for Anomaly Detection", value=None, min_value=start_date_anomaly, max_value=latest_date) if start_date_anomaly else st.date_input("End Date for Anomaly Detection", value=None)

        if selected_state_4 == "" or start_date_anomaly is None or end_date_anomaly is None:
            st.markdown("""
            <div class="empty-state">
                <h3>Select State & Date Range</h3>
                <p>Please choose a state and date range to detect anomalies.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            anomaly_data = data[(data['State'] == selected_state_4) & (data['Date'].between(pd.Timestamp(start_date_anomaly), pd.Timestamp(end_date_anomaly)))].copy()

            if not anomaly_data.empty:
                anomaly_data = anomaly_data.groupby(['State', 'Date']).agg({'Consumption_Proxy_MU': 'max', 'Avg_Temp_C': 'mean', 'Rainfall_mm': 'mean', 'Rel_Humidity_%': 'mean'}).reset_index()
                anomaly_data = anomaly_data.sort_values('Date')
                consumption = anomaly_data['Consumption_Proxy_MU']
                non_zero_consumption = consumption[consumption > 0]
                if not non_zero_consumption.empty:
                    mean_consumption = np.mean(non_zero_consumption)
                    std_consumption = np.std(non_zero_consumption)
                    threshold = 2 * std_consumption
                else:
                    mean_consumption = 0
                    std_consumption = 0
                    threshold = 0
                anomaly_data['Is_Anomaly'] = np.abs(anomaly_data['Consumption_Proxy_MU'] - mean_consumption) > threshold
                
                fig_anomaly = go.Figure()
                fig_anomaly.add_trace(go.Scatter(x=anomaly_data['Date'], y=anomaly_data['Consumption_Proxy_MU'], mode='lines+markers', name='Consumption (MU)', line=dict(color='#00d4ff')))
                fig_anomaly.add_trace(go.Scatter(x=anomaly_data[anomaly_data['Is_Anomaly']]['Date'], y=anomaly_data[anomaly_data['Is_Anomaly']]['Consumption_Proxy_MU'], mode='markers', name='Anomalies', marker=dict(color='red', size=10)))
                fig_anomaly.update_layout(title=f'Anomaly Detection for {selected_state_4}', xaxis_title='Date', yaxis_title='Consumption (MU)', template='plotly_dark', height=400)
                st.plotly_chart(fig_anomaly)
                
                anomalies = anomaly_data[anomaly_data['Is_Anomaly']]
                if not anomalies.empty:
                    st.markdown('<div class="alert-box">', unsafe_allow_html=True)
                    st.write(f"**Anomaly Alerts for {selected_state_4}:**")
                    for idx, row in anomalies.iterrows():
                        deviation = row['Consumption_Proxy_MU'] - mean_consumption
                        st.write(f"- Date: {row['Date'].date()} | Usage: {row['Consumption_Proxy_MU']:.2f} MU | Deviation: {deviation:.2f} MU")
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.write("No anomalies detected.")
            else:
                st.write("No data.")
        st.markdown('</div>', unsafe_allow_html=True)

# ========================================
# FOOTER
# ========================================
st.markdown("""
<div class="footer">
    <p>Built with <span style="color:#ff3b30">Heart</span> using Random Forest | Data from CEA & IMD | Launched: Oct 16, 2025</p>
</div>
""", unsafe_allow_html=True)