
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="WeatherScope",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ WeatherScope — Historical Weather Analysis")
st.caption("Seattle Daily Weather Analysis (2012–2015)")

sns.set_theme(style="whitegrid")


@st.cache_data
def load_data():
    df = pd.read_csv("weather_data.csv")
    df.columns = df.columns.str.strip().str.lower()

    # Dataset contains Seattle only
    df["location"] = "Seattle"

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    for col in ["precipitation", "temp_max", "temp_min", "wind"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["date", "temp_max", "temp_min"])
    df["temp_avg"] = (df["temp_max"] + df["temp_min"]) / 2

    return df


try:
    df = load_data()
except Exception as e:
    st.error("CSV file could not be loaded.")
    st.code(str(e))
    st.stop()


# SIDEBAR FILTERS
st.sidebar.header("Dashboard Filters")

locations = sorted(df["location"].unique())

selected_locations = st.sidebar.multiselect(
    "Select Location",
    locations,
    default=locations
)

min_date = df["date"].min().date()
max_date = df["date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered = df[df["location"].isin(selected_locations)].copy()

if len(date_range) == 2:
    filtered = filtered[
        filtered["date"].dt.date.between(
            date_range[0], date_range[1]
        )
    ]

if filtered.empty:
    st.warning("No data available for selected filters.")
    st.stop()


# KPI CARDS
st.subheader("Weather Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Average Temperature",
    f"{filtered['temp_avg'].mean():.1f} °C"
)

c2.metric(
    "Highest Temperature",
    f"{filtered['temp_max'].max():.1f} °C"
)

c3.metric(
    "Total Rainfall",
    f"{filtered['precipitation'].sum():.1f} mm"
)

c4.metric(
    "Total Weather Records",
    f"{len(filtered):,}"
)


# GRAPH 1: TEMPERATURE DISTRIBUTION
st.subheader("Weather Patterns")

left, right = st.columns(2)

with left:
    fig, ax = plt.subplots()
    sns.histplot(filtered["temp_avg"], kde=True, ax=ax)
    ax.set_title("Average Temperature Distribution")
    ax.set_xlabel("Temperature (°C)")
    st.pyplot(fig)
    plt.close(fig)


# GRAPH 2: TEMPERATURE VS RAINFALL
with right:
    fig, ax = plt.subplots()
    sns.scatterplot(
        data=filtered,
        x="temp_avg",
        y="precipitation",
        hue="weather",
        ax=ax
    )
    ax.set_title("Temperature vs Rainfall")
    st.pyplot(fig)
    plt.close(fig)


# GRAPH 3: TEMPERATURE OVER TIME
st.subheader("Temperature Trend")

fig, ax = plt.subplots(figsize=(12, 4))

sns.lineplot(
    data=filtered,
    x="date",
    y="temp_avg",
    ax=ax
)

ax.set_title("Daily Average Temperature Over Time")
ax.set_ylabel("Temperature (°C)")
plt.xticks(rotation=30)

st.pyplot(fig)
plt.close(fig)


# GRAPH 4: MONTHLY RAINFALL
st.subheader("Monthly Rainfall")

monthly = filtered.copy()
monthly["month"] = monthly["date"].dt.month_name()

rainfall = (
    monthly.groupby("month", sort=False)["precipitation"]
    .sum()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(10, 4))

sns.barplot(
    data=rainfall,
    x="month",
    y="precipitation",
    ax=ax
)

ax.set_title("Rainfall by Month")
ax.set_ylabel("Rainfall (mm)")
plt.xticks(rotation=30)

st.pyplot(fig)
plt.close(fig)


# GRAPH 5: WEATHER CONDITIONS
st.subheader("Weather Condition Frequency")

weather_counts = (
    filtered["weather"]
    .value_counts()
    .reset_index()
)

weather_counts.columns = ["weather", "days"]

fig, ax = plt.subplots()

sns.barplot(
    data=weather_counts,
    x="weather",
    y="days",
    ax=ax
)

ax.set_title("Number of Days by Weather Condition")
plt.xticks(rotation=25)

st.pyplot(fig)
plt.close(fig)


# GRAPH 6: CORRELATION HEATMAP
st.subheader("Correlation Heatmap")

numeric = filtered[
    ["precipitation", "temp_max", "temp_min", "wind", "temp_avg"]
]

fig, ax = plt.subplots(figsize=(8, 5))

sns.heatmap(
    numeric.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=ax
)

ax.set_title("Weather Variables Correlation")

st.pyplot(fig)
plt.close(fig)


# MAIN FINDINGS
st.subheader("Main Findings")

st.write(
    f"- Average temperature: **{filtered['temp_avg'].mean():.1f} °C**"
)

st.write(
    f"- Highest maximum temperature: **{filtered['temp_max'].max():.1f} °C**"
)

st.write(
    f"- Total rainfall: **{filtered['precipitation'].sum():.1f} mm**"
)

st.write(
    f"- Most common weather condition: **{filtered['weather'].mode().iloc[0]}**"
)

st.write(
    "- The dataset contains daily weather records for Seattle from 2012 to 2015."
)


# RAW DATA
if st.checkbox("Show Raw Weather Data"):
    st.dataframe(filtered, use_container_width=True)
