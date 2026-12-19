
# SpaceX Falcon 9 First Stage Landing Prediction

![Python](https://img.shields.io/badge/Python-Data%20Science-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Classification-green)
![SQL](https://img.shields.io/badge/SQL-Data%20Analysis-orange)
![Status](https://img.shields.io/badge/Status-Completed-success)

## Project Overview

This project was completed as part of the IBM Data Science Professional Certificate on Coursera.

The main objective is to analyze historical SpaceX Falcon 9 launch data and predict whether the first stage of the rocket will land successfully.

Successful first-stage recovery allows SpaceX to reuse rocket boosters, potentially reducing launch costs.

This project covers the complete data science lifecycle, including data collection, data wrangling, exploratory data analysis, interactive visualization, feature engineering, and machine learning classification.

**Key Result:** Compared four machine learning classifiers using 90 historical Falcon 9 launches. All four achieved 83.33% test accuracy (15/18), with the Decision Tree achieving the highest mean cross-validation accuracy of 87.68%.

## Project Objectives

- Collect and prepare historical SpaceX launch data.
- Perform exploratory data analysis using Python and SQL.
- Identify factors associated with successful rocket landings.
- Analyze launch site locations using interactive geographical maps.
- Develop an interactive dashboard using Plotly Dash.
- Train and evaluate machine learning classification models.
- Compare model performance and identify useful insights.

## Technologies and Tools

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Data Collection | Requests, BeautifulSoup, REST API |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | SQLite |
| Geospatial Analysis | Folium |
| Interactive Dashboard | Plotly, Dash |
| Machine Learning | Scikit-learn |
| Development Environment | Jupyter Notebook, Cloud IDE |
| Version Control | GitHub |

## Project Methodology

### 1. Data Collection

- SpaceX REST API data collection workflow.
- Web scraping using BeautifulSoup.
- Historical launch data provided by IBM Skills Network.

### 2. Data Wrangling

- Missing value analysis.
- Data cleaning and filtering.
- Creation of binary landing outcome labels.

Landing classes:

- Class 0: Unsuccessful landing or no successful landing recorded.
- Class 1: Successful landing.

### 3. Exploratory Data Analysis

- SQL queries for historical launch analysis.
- Flight number and payload mass analysis.
- Launch site and orbit analysis.
- Yearly landing success trends.

### 4. Interactive Visual Analytics

- Geographical visualization using Folium.
- Launch site locations and landing outcome markers.
- Geographical proximity analysis.
- Interactive Plotly Dash dashboard with dropdown filters and a payload range slider.

### 5. Feature Engineering

- Selection of relevant input features.
- One-hot encoding of categorical variables.
- Conversion of features into numerical format.

The machine learning dataset contains 90 launch records and 83 input features.

### 6. Machine Learning

The following classification models were trained and evaluated:

- Logistic Regression
- Support Vector Machine (SVM)
- Decision Tree
- K-Nearest Neighbors (KNN)

Model development included:

- Feature standardization
- 80/20 training and testing split
- GridSearchCV hyperparameter tuning
- 10-fold cross-validation
- Confusion matrix analysis
- Accuracy, precision, recall, and F1-score evaluation

## Machine Learning Results

| Model | Cross-Validation Accuracy | Test Accuracy |
|---|---:|---:|
| Logistic Regression | 84.64% | 83.33% |
| Support Vector Machine | 84.82% | 83.33% |
| Decision Tree | 87.68% | 83.33% |
| K-Nearest Neighbors | 84.82% | 83.33% |

All four models achieved the same test accuracy of 83.33%.

The Decision Tree achieved the highest cross-validation accuracy of 87.68%.

### Model Evaluation Metrics

| Metric | Result for All Four Models |
|---|---:|
| Accuracy | 83.33% |
| Precision | 80.00% |
| Recall | 100.00% |
| F1-Score | 88.89% |

### Model Accuracy Comparison

![Model Accuracy Comparison](visualizations/machine_learning/05_model_accuracy_comparison.png)

### Decision Tree Confusion Matrix

![Decision Tree Confusion Matrix](visualizations/machine_learning/03_decision_tree_confusion_matrix.png)

## Interactive Dashboard Findings

The dashboard dataset contains 56 historical launch records.

| Finding | Result |
|---|---|
| Highest number of successful landings | KSC LC-39A (10) |
| Highest launch site success rate | KSC LC-39A (76.92%) |
| Highest success rate payload range | 3,000–4,000 kg (72.73%) |
| Lowest success rate payload range | 6,000–7,000 kg (0%) |
| Highest observed booster success rate | B5 (100%) |

The B5 booster result is based on only one launch and should be interpreted cautiously.

### Dashboard Preview

![Interactive Dashboard](visualizations/dashboard/01_all_sites_pie_chart.png)

![Payload Analysis](visualizations/dashboard/06_payload_scatter_all_sites.png)

## Geospatial Analysis

Folium was used to visualize launch site locations, landing outcomes, and distances between a selected launch site and nearby geographical features.

![Launch Site Locations](visualizations/folium/01_launch_site_locations.png)

![Geographical Proximity Analysis](visualizations/folium/05_launch_site_proximity_analysis.png)

## Innovative Insights

- All four trained models outperformed the majority-class baseline of 66.67%.
- The improvement in test accuracy was approximately 16.67 percentage points.
- All models correctly identified every successful landing in the test dataset.
- Three unsuccessful landings were incorrectly predicted as successful.
- Success rates should be interpreted alongside sample sizes.
- Payload mass alone is insufficient to reliably explain landing success.

## Project Structure

| Folder | Description |
|---|---|
| [notebooks](notebooks/) | Completed Jupyter notebooks |
| [dashboard](dashboard/) | Interactive dashboard and analysis scripts |
| [datasets](datasets/) | Historical and processed datasets |
| [visualizations](visualizations/) | Graphs, maps, and dashboard screenshots |
| [results](results/) | Model evaluation and analytical results |

## Completed Labs

| No. | Lab | Notebook / Script |
|---|---|---|
| 1 | Data Collection using API | [Notebook](notebooks/01_data_collection_api.ipynb) |
| 2 | Data Collection using Web Scraping | [Notebook](notebooks/02_data_collection_webscraping.ipynb) |
| 3 | Data Wrangling | [Notebook](notebooks/03_data_wrangling.ipynb) |
| 4 | Exploratory Data Analysis using SQL | [Notebook](notebooks/04_eda_sql.ipynb) |
| 5 | EDA with Data Visualization | [Notebook](notebooks/05_eda_visualization.ipynb) |
| 6 | Interactive Maps using Folium | [Notebook](notebooks/06_interactive_folium_maps.ipynb) |
| 7 | Interactive Plotly Dash Dashboard | [Python Script](dashboard/spacex-dash-app.py) |
| 8 | Machine Learning Prediction | [Notebook](notebooks/08_machine_learning_prediction.ipynb) |

## How to Run the Project

### Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn scikit-learn folium plotly dash requests beautifulsoup4 jupyter
```

### Run Jupyter Notebooks

```bash
jupyter notebook
```

Open the notebooks in sequential order.

Some notebooks use IBM Skills Network hosted datasets and may require internet access or environment-specific adjustments.

### Run the Interactive Dashboard

```bash
cd dashboard
python spacex-dash-app.py
```

Open the following address in a web browser:

http://localhost:8050

## Limitations and Future Work

- The live SpaceX API was unavailable during the initial data collection exercise, so an IBM-provided historical dataset was used as a fallback.
- Different course labs use different historical dataset subsets.
- The machine learning dataset contains only 90 observations.
- Model evaluation is based on a test set of only 18 observations.
- Feature standardization followed the course workflow and was performed before the train-test split. Future work should use a preprocessing pipeline to avoid data leakage.
- Larger datasets and additional validation could improve confidence in the results.

## Conclusion

This project demonstrates an end-to-end data science workflow for analyzing and predicting SpaceX Falcon 9 first-stage landing outcomes.

All four machine learning models achieved a test accuracy of 83.33%, while the Decision Tree achieved the highest cross-validation accuracy.

The project also demonstrates the importance of exploratory data analysis, interactive visualization, model evaluation, and careful interpretation of statistical results.

## Author

**Hafiz Muhammad Haris Attique**

IBM Data Science Professional Certificate — Applied Data Science Capstone Project

## Acknowledgements

- IBM Skills Network
- Coursera
- SpaceX
- Wikipedia
- Open-source Python community

The project uses educational datasets and starter materials provided through the IBM Data Science Professional Certificate.
