# WeatherScope — Historical Weather Analysis

A Python, Pandas, Matplotlib, Seaborn and Streamlit project exploring historical daily weather observations across locations.

## Dataset
Download the actual CSV directly (not the Kaggle notebook):
https://raw.githubusercontent.com/observablehq/sample-datasets/main/weather.csv

Save the downloaded file in this project folder with the exact name **weather_data.csv**.
The dataset fields are `location`, `date`, `precipitation`, `temp_max`, `temp_min`, `wind`, and `weather`. It is a small public sample dataset (about 119 KB).

## Questions explored
1. What is the distribution of daily average temperature?
2. How does rainfall vary across observations?
3. What is the distribution of wind speed?
4. How is average temperature related to precipitation?
5. How does average temperature change over time and across locations?

Note: this dataset contains locations, not country names, so the project compares locations rather than countries.

## Run locally
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Files
- `weather_data.csv` — download from the dataset link above
- `weather_analysis.ipynb` — full notebook analysis
- `app.py` — interactive dashboard
- `requirements.txt` — dependencies
