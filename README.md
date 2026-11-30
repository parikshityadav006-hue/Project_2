# CarbonSense 🌿
### Carbon Emission Calculator and Advisor

CarbonSense is a web-based project that helps users estimate their carbon emissions based on their daily activities and lifestyle.

The main aim of this project is to make people aware of their carbon footprint and help them understand how their daily choices affect the environment.

The project uses a Machine Learning model to predict carbon emissions and provides an easy way to explore the results.

## Features

- Quick carbon emission calculator
- AI-based carbon emission prediction
- Carbon emission result cards
- Data visualization for emission estimates
- Simple and user-friendly interface
- Basic suggestions to help users reduce their carbon footprint

## Technologies Used

| Technology | Use |
|---|---|
| HTML | Creating the webpage structure |
| CSS | Designing and styling the website |
| JavaScript | Handling calculator actions and frontend logic |
| Python | Backend and machine learning |
| Flask | Connecting the frontend with the backend |
| Pandas | Reading and handling the dataset |
| Scikit-learn | Training and evaluating the ML model |
| Random Forest Regression | Predicting carbon emissions |

## Machine Learning Model

CarbonSense uses a Random Forest Regression model.

The model was trained using a dataset containing 10,000 records and 19 input features. The target column is `CarbonEmission`.

The dataset was divided into:

- 80% training data — 8,000 records
- 20% testing data — 2,000 records

The model learns from the input data and predicts the carbon emission value for a user.

## Model Evaluation Results

The model was tested using different evaluation metrics.

| Metric | Result |
|---|---:|
| R² Score | 0.9258 |
| R² Percentage | 92.58% |
| MAE | 210.82 kg CO₂ |
| MSE | 77,097.99 |
| RMSE | 277.67 kg CO₂ |
| MAPE | 10.06% |
| MAPE-based accuracy estimate | 89.94% |

The model performed better than the simple mean baseline.

The baseline MAE was 777.22 kg CO₂, while the Random Forest model achieved an MAE of 210.82 kg CO₂.

*Note: R² and the MAPE-based accuracy estimate are different evaluation measures. The 89.94% value is calculated as 100 minus MAPE and is not traditional classification accuracy.*

## Project Structure

```text
carbonsense/
│
├── Frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── canopy.jpg
│
├── backend/
│   └── app.py
│
├── ml/
│   ├── carbon_model.pkl
│   └── dataset_inspection.py
│
├── dataset/
│   └── processed_carbon_data.csv
│
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/parikshityadav006-hue/Project_2.git
```

### 2. Open the project folder

```bash
cd Project_2
```

### 3. Create and activate a virtual environment

```bash
python3 -m venv venv
```

For Mac:

```bash
source venv/bin/activate
```

### 4. Install the required libraries

```bash
pip install flask pandas numpy scikit-learn joblib
```

### 5. Start the backend

```bash
python -m backend.app
```

The Flask backend will start and handle the calculator and prediction requests.

### 6. Run the frontend

Open the `Frontend` folder in VS Code.

Right-click `index.html` and select **Open with Live Server**.

The CarbonSense website will open in your browser.

## API Endpoints

The backend provides the following endpoints:

| Endpoint | Purpose |
|---|---|
| `/health` | Checks whether the backend is running |
| `/api/calculate` | Calculates a quick carbon emission estimate |
| `/api/predict` | Predicts carbon emissions using the ML model |

## Project Learning

This project helped us understand and apply concepts from:

- Machine Learning
- Data Visualization
- Probability and Statistics
- Software Engineering
- Full Stack Development

## Future Improvements

- Improve the prediction model with more data
- Add more emission categories
- Improve carbon reduction suggestions
- Add user accounts and saved results
- Use updated emission factors for better estimates

## Conclusion

CarbonSense is a simple attempt to use technology to spread awareness about carbon emissions.

It combines a website, a backend, a dataset and a machine learning model to make carbon emission estimation easier to understand and use.

This project was developed as a college-level learning project.
