# SpaceX Falcon 9 First-Stage Landing Prediction
**Author:** Kaustubh Anil Redij

IBM Data Science Capstone: predicts whether a Falcon 9 first stage lands successfully.

## Contents
| File | Purpose |
|---|---|
| 01-data-collection-api.ipynb | SpaceX REST API data collection |
| 02-web-scraping.ipynb | Wikipedia launch table scraping |
| 03-data-wrangling.ipynb | Cleaning and landing `Class` label |
| 04-eda-sql.ipynb | EDA with SQL (SQLite) |
| 05-eda-visualization.ipynb | EDA with Matplotlib / Seaborn |
| 06-folium-map.ipynb | Interactive launch site map |
| spacex_dash_app.py | Plotly Dash dashboard (`python spacex_dash_app.py`) |
| 07-machine-learning-prediction.ipynb | LR, SVM, Decision Tree, KNN with GridSearchCV |
| Data Science Capstone Project Report.pdf | Final presentation |

## Run
`pip install -r requirements.txt`, then run notebooks in order.

## Key results
All four models reached 83.3% test accuracy; Decision Tree had the best cross-validated accuracy (89.1%).
