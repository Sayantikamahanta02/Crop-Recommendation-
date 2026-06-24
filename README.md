# Crop-Recommendation-System
Machine Learning project for crop recommendation based on soil and environmental conditions

## Overview

The Crop Recommendation System is a Machine Learning project that recommends the most suitable crop based on soil nutrients and environmental conditions.

The system uses a Random Forest Classifier trained on agricultural data to predict the best crop for cultivation.

---

## Objective

To assist farmers and agricultural professionals in selecting the most suitable crop by analyzing:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- pH Value
- Rainfall

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- LabelEncoder
- Random Forest Classifier

---

## Dataset Features

| Feature | Description |
|----------|------------|
| N | Nitrogen content in soil |
| P | Phosphorus content in soil |
| K | Potassium content in soil |
| Temperature | Temperature in °C |
| Humidity | Humidity percentage |
| pH | Soil pH value |
| Rainfall | Rainfall in mm |
| Label | Recommended crop |

---

## Machine Learning Workflow

1. Data Loading
2. Data Exploration
3. Data Preprocessing
4. Label Encoding
5. Train-Test Split
6. Model Training
7. Model Evaluation
8. Crop Prediction

---

## Model Used

Random Forest Classifier

```python
model = RandomForestClassifier(n_estimators=4)
```

---

## Accuracy

The model accuracy is calculated using:

```python
accuracy_score(y_test, predict_result)
```

---

## How to Run

### Install Dependencies

```bash
pip install pandas scikit-learn
```

### Run Project

```bash
python crop_recommendation.py
```

### Example Input

```text
Nitrogen (N): 90
Phosphorus (P): 42
Potassium (K): 43
Temperature: 20.8
Humidity: 82
pH: 6.5
Rainfall: 202
```

### Example Output

```text
Predicted Crop: rice
```

---

## Project Structure

```text
Crop_Recommendation/
│
├── Crop_recommendation.csv
├── crop_recommendation.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Future Improvements

- Increase model accuracy
- Hyperparameter tuning
- Build a web application using Flask or Streamlit
- Deploy on cloud platforms

---

## Author

**Sayantika Mahanta**

GitHub: https://github.com/Sayantikamahanta02