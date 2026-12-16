# 🌍 Earthquake Data Analysis & Predictive ML Dashboard

[![CI](https://github.com/dev-gulshanpratap/Earthquake_Dashboard/actions/workflows/ci.yml/badge.svg)](https://github.com/dev-gulshanpratap/Earthquake_Dashboard/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-059669?style=flat-square)](./LICENSE)
![Python](https://img.shields.io/badge/Python-3.10--3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Random_Forest-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Visualizations-3F4F75?style=flat-square&logo=plotly&logoColor=white)

An interactive Exploratory Data Analysis (EDA), Geospatial Mapping, and Tsunami Risk Prediction dashboard built with **Python**, **Streamlit**, **Plotly**, **Folium**, and **Scikit-Learn** on a cleaned 1,000-event global seismic dataset.

---

## Analytics & ML Pipeline

```mermaid
flowchart LR
    Data["Earthquake_Cleaned.csv (1,000 Seismic Events)"] --> Filters["Dynamic Sidebar Filters (Country, Year, Magnitude)"]
    Filters --> EDA["KPI Metrics & Plotly Charts (Distribution, Yearly Trend, Severity)"]
    Filters --> Map["Folium Geospatial Map & Correlation Heatmap"]
    Features["10 Seismic Features (Mag, Depth, Lat, Lon, CDI, MMI, SIG, Gap, Dmin, NST)"] --> Scaler["StandardScaler (scaler.pkl)"]
    Scaler --> RF["Random Forest Classifier (Earthquake_RF_Model.pkl)"]
    RF --> Pred["Real-Time Tsunami Likelihood Prediction"]
```

---

## Key Features

- **Executive KPI Summary**: Total earthquakes, average & max magnitude, tsunami count, and affected countries.
- **Interactive Filtering & Export**: Filter seismic records by country, year, and magnitude range with one-click CSV export.
- **Exploratory Visualizations**: Magnitude histograms, annual trend lines, top-10 country bar charts, tsunami donut distribution, alert levels, and seismic correlation heatmap.
- **Geospatial Seismic Map**: Interactive `Folium` world map (`CartoDB positron`) with magnitude-scaled circle markers and depth/location popups.
- **ML Tsunami Prediction**: Pre-trained Random Forest model (`90.5%` accuracy, `95.1%` ROC-AUC benchmark) with feature scaling (`scaler.pkl`) and real-time inference inputs.

---

## Project Structure

```text
Earthquake_Dashboard/
├── app.py                     # Main Streamlit dashboard & ML inference UI
├── Earthquake_Cleaned.csv     # Cleaned seismic dataset (1,000 rows, 24 columns)
├── Earthquake_RF_Model.pkl    # Trained Random Forest Classifier
├── scaler.pkl                 # Fitted StandardScaler for 10 input features
├── tests/
│   └── test_earthquake.py     # Pytest suite verifying data, artifacts & model inference
├── requirements.txt           # Python dependencies
└── LICENSE                    # MIT License
```

---

## Local Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run automated tests
pytest -v

# Launch the Streamlit dashboard
streamlit run app.py
```

---

## License

Licensed under the [MIT License](./LICENSE).
