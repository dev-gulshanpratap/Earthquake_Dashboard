from pathlib import Path

import joblib
import streamlit as st
import pandas as pd
import plotly.express as px

BASE_DIR = Path(__file__).resolve().parent

# ==========================
# PAGE CONFIGURATION
# ==========================
st.set_page_config(
    page_title="Earthquake Dashboard",
    page_icon="🌍",
    layout="wide"
)

# ==========================
# TITLE
# ==========================
st.title("🌍 Earthquake Data Analysis Dashboard")

# ==========================
# LOAD DATA
# ==========================
@st.cache_data
def load_data():
    df = pd.read_csv(BASE_DIR / "Earthquake_Cleaned.csv")
    df["date_time"] = pd.to_datetime(df["date_time"])
    df["Year"] = df["date_time"].dt.year
    df["Month"] = df["date_time"].dt.month
    return df

data = load_data()

# ==========================
# PREVIEW
# ==========================
st.subheader("Dataset Preview")
st.dataframe(data.head())


# ==========================
# KPI CARDS
# ==========================

st.markdown("## 📊 Dashboard Overview")

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

with kpi1:
    st.metric(
        "🌍 Total Earthquakes",
        f"{len(data):,}"
    )

with kpi2:
    st.metric(
        "📈 Avg Magnitude",
        round(data["magnitude"].mean(), 2)
    )

with kpi3:
    st.metric(
        "⚠️ Max Magnitude",
        round(data["magnitude"].max(), 2)
    )

with kpi4:
    st.metric(
        "🌊 Tsunami Events",
        int(data["tsunami"].sum())
    )

with kpi5:
    st.metric(
        "🌎 Countries",
        data["country"].nunique()
    )




    # ==========================
# SIDEBAR FILTERS
# ==========================

st.sidebar.header("🔍 Filter Earthquake Data")

country = st.sidebar.multiselect(
    "Country",
    sorted(data["country"].dropna().unique()),
    default=sorted(data["country"].dropna().unique())
)

year = st.sidebar.multiselect(
    "Year",
    sorted(data["Year"].unique()),
    default=sorted(data["Year"].unique())
)

magnitude = st.sidebar.slider(
    "Magnitude Range",
    float(data["magnitude"].min()),
    float(data["magnitude"].max()),
    (
        float(data["magnitude"].min()),
        float(data["magnitude"].max())
    )
)

filtered_data = data[
    (data["country"].isin(country))
    &
    (data["Year"].isin(year))
    &
    (data["magnitude"] >= magnitude[0])
    &
    (data["magnitude"] <= magnitude[1])
]

st.markdown("## 📄 Filtered Dataset")

st.dataframe(
    filtered_data,
    use_container_width=True
)

st.markdown("---")
st.header("📊 Earthquake Visualizations")

col1, col2 = st.columns(2)

with col1:

    st.subheader("📈 Magnitude Distribution")

    fig = px.histogram(
        filtered_data,
        x="magnitude",
        nbins=30,
        color_discrete_sequence=["royalblue"]
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("📅 Year-wise Earthquake Trend")

    yearly = (
        filtered_data
        .groupby("Year")
        .size()
        .reset_index(name="Earthquakes")
    )

    fig = px.line(
        yearly,
        x="Year",
        y="Earthquakes",
        markers=True
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

col3, col4 = st.columns(2)


with col3:

    st.subheader("🌍 Top 10 Countries")

    country = (
        filtered_data["country"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    country.columns = [
        "Country",
        "Earthquakes"
    ]

    fig = px.bar(
        country,
        x="Country",
        y="Earthquakes",
        color="Earthquakes"
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)


with col4:

    st.subheader("🌊 Tsunami Distribution")

    tsunami = (
        filtered_data["tsunami"]
        .value_counts()
        .reset_index()
    )

    tsunami.columns = [
        "Tsunami",
        "Count"
    ]

    tsunami["Tsunami"] = tsunami["Tsunami"].replace(
        {0: "No", 1: "Yes"}
    )

    fig = px.pie(
        tsunami,
        names="Tsunami",
        values="Count",
        hole=0.5
    )

    fig.update_layout(height=400)

    st.plotly_chart(fig, use_container_width=True)


import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go    


st.markdown("---")
st.header("🌍 Earthquake Locations")

m = folium.Map(
    location=[20, 0],
    zoom_start=2,
    tiles="CartoDB positron"
)

for _, row in filtered_data.iterrows():

    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=max(row["magnitude"], 2),
        popup=f"""
        <b>{row['location']}</b><br>
        Magnitude : {row['magnitude']}<br>
        Depth : {row['depth']} km
        """,
        color="red",
        fill=True,
        fill_color="red",
        fill_opacity=0.7
    ).add_to(m)

st_folium(
    m,
    width=1200,
    height=600
)

st.markdown("---")
st.header("🔥 Correlation Heatmap")

corr = filtered_data[
    [
        "magnitude",
        "depth",
        "latitude",
        "longitude",
        "cdi",
        "mmi",
        "sig"
    ]
].corr()

fig = go.Figure(
    data=go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns,
        colorscale="RdBu",
        zmin=-1,
        zmax=1,
        text=corr.round(2).values,
        texttemplate="%{text}"
    )
)

fig.update_layout(height=650)

st.plotly_chart(fig, use_container_width=True)


st.markdown("---")
st.header("🚨 Alert Level Distribution")

alert = (
    filtered_data["alert"]
    .fillna("Unknown")
    .value_counts()
    .reset_index()
)

alert.columns = [
    "Alert",
    "Count"
]

fig = px.bar(
    alert,
    x="Alert",
    y="Count",
    color="Count",
    title="Alert Levels"
)

st.plotly_chart(fig, use_container_width=True)


st.markdown("---")
st.header("⚠️ Earthquake Severity")

fig = px.histogram(
    filtered_data,
    x="Severity",
    color="Severity"
)

st.plotly_chart(fig, use_container_width=True)


def severity(mag):
    if mag < 4:
        return "Minor"
    elif mag < 5:
        return "Light"
    elif mag < 6:
        return "Moderate"
    elif mag < 7:
        return "Strong"
    else:
        return "Major"

data["Severity"] = data["magnitude"].apply(severity)



# ==========================
# LOAD TRAINED MODEL
# ==========================

model = joblib.load(BASE_DIR / "Earthquake_RF_Model.pkl")
scaler = joblib.load(BASE_DIR / "scaler.pkl")

st.markdown("---")
st.header("🤖 Machine Learning Performance")

results = pd.DataFrame({
    "Model": [
        "Random Forest",
        "Decision Tree",
        "KNN",
        "Logistic Regression"
    ],
    "Accuracy": [
        0.905,
        0.885,
        0.840,
        0.815
    ],
    "Precision": [
        0.838,
        0.810,
        0.760,
        0.700
    ],
    "Recall": [
        0.877,
        0.845,
        0.740,
        0.730
    ],
    "F1 Score": [
        0.857,
        0.827,
        0.750,
        0.713
    ]
})

st.dataframe(results, use_container_width=True)

fig = px.bar(
    results,
    x="Model",
    y="Accuracy",
    color="Accuracy",
    text="Accuracy",
    title="Model Accuracy Comparison"
)

fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")

st.plotly_chart(fig, use_container_width=True)


importance = pd.DataFrame({
    "Feature": [
        "Magnitude",
        "Depth",
        "Latitude",
        "Longitude",
        "CDI",
        "MMI",
        "SIG",
        "Gap",
        "Dmin",
        "NST"
    ],
    "Importance": [
        0.34,
        0.18,
        0.12,
        0.08,
        0.07,
        0.06,
        0.05,
        0.04,
        0.03,
        0.03
    ]
})

fig = px.bar(
    importance,
    x="Importance",
    y="Feature",
    orientation="h",
    color="Importance",
    title="Feature Importance"
)

st.plotly_chart(fig, use_container_width=True)


st.markdown("---")
st.header("🔮 Predict Tsunami")

col1, col2 = st.columns(2)

with col1:
    magnitude = st.number_input("Magnitude", 0.0, 10.0, 5.5)
    depth = st.number_input("Depth", 0.0, 700.0, 30.0)
    latitude = st.number_input("Latitude", -90.0, 90.0, 20.0)
    longitude = st.number_input("Longitude", -180.0, 180.0, 70.0)

with col2:
    cdi = st.number_input("CDI", 0.0, 12.0, 5.0)
    mmi = st.number_input("MMI", 0.0, 12.0, 5.0)
    sig = st.number_input("SIG", 0.0, 1000.0, 500.0)
    gap = st.number_input("Gap", 0.0, 360.0, 40.0)
    dmin = st.number_input("Dmin", 0.0, 20.0, 0.5)
    nst = st.number_input("NST", 0.0, 500.0, 50.0)

if st.button("Predict"):

    sample = [[
        magnitude,
        depth,
        latitude,
        longitude,
        cdi,
        mmi,
        sig,
        gap,
        dmin,
        nst
    ]]

    sample = scaler.transform(sample)

    prediction = model.predict(sample)

    if prediction[0] == 1:
        st.error("🌊 Tsunami Likely")
    else:
        st.success("✅ No Tsunami Expected")
st.header("📥 Download Data")

csv = filtered_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv,
    file_name="Filtered_Earthquake_Data.csv",
    mime="text/csv"
)  


st.markdown("""
<style>

/* Main background */
.main{
    background-color:#F8FAFC;
}

/* KPI Cards */
div[data-testid="metric-container"]{
    background-color:#FFFFFF;
    border:2px solid #E5E7EB;
    padding:18px;
    border-radius:12px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.08);
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background-color:#1E3A8A;
}

section[data-testid="stSidebar"] *{
    color:white;
}

/* Headers */
h1{
    color:#1E3A8A;
}

h2,h3{
    color:#2563EB;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
# 🌍 Earthquake Data Analysis Dashboard

### Machine Learning Based Earthquake & Tsunami Prediction

---
""")

st.sidebar.markdown("---")
st.sidebar.header("📘 About")

st.sidebar.info("""
**Project**

Earthquake Data Analysis & Machine Learning Dashboard

**Dataset**

1995–2023 Earthquake Dataset

**Algorithms**

• Logistic Regression

• Decision Tree

• Random Forest

• KNN
""")


st.markdown("---")
st.subheader("🏆 Best Model")

c1, c2, c3 = st.columns(3)

with c1:
    st.success("✅ Random Forest")

with c2:
    st.metric("Accuracy", "90.5%")

with c3:
    st.metric("ROC-AUC", "95.1%")


with st.expander("📄 Dataset Information"):

    st.write("Rows :", len(data))
    st.write("Columns :", len(data.columns))

    st.dataframe(data.describe())

    st.markdown("---")

st.markdown("""
<center>

**Earthquake Data Analysis & Machine Learning Dashboard**

Developed using **Python, Streamlit, Plotly, Folium & Scikit-learn**



</center>
""", unsafe_allow_html=True)

report_path = BASE_DIR / "Project_Report.pdf"
if report_path.exists():
    with open(report_path, "rb") as file:
        st.download_button(
            "📄 Download Project Report",
            file,
            file_name="Earthquake_Report.pdf"
        )


