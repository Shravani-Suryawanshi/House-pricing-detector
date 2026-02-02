#  Basic House Price Prediction (Linear Regression + Streamlit)

This is a beginner-friendly Machine Learning project that predicts house prices based on simple housing features.

The model is built using Scikit-Learn (Linear Regression) and deployed using Streamlit.

---

#  Features

- Predict house price based on:
  - Square Footage (SqFt)
  - Number of Bedrooms
  - Number of Bathrooms
  - Number of Offers
- Clean and interactive Streamlit UI
- Real-time prediction
- Model saved using joblib

---

#  Machine Learning Workflow

1. Load dataset (House Price.csv)
2. Data preprocessing
3. Train-test split
4. Linear Regression model training
5. Model evaluation (MSE, R² Score)
6. Model saved as: house_price_model.pkl
7. Deployment using Streamlit

---

#  Project Structure

HOUSE PRICING DETECTOR/
│
├── house_price_prediction.ipynb   # Model training notebook
├── House Price.csv                # Dataset
├── house_price_model.pkl          # Trained model
├── app.py                         # Streamlit application
├── README.md
└── requirements.txt

---

#  Installation

1. Clone the repository:

   git clone <your-repo-link>
   cd HOUSE-PRICING-DETECTOR

2. Install dependencies:

   pip install -r requirements.txt

3. Run the Streamlit app:

   streamlit run app.py

---

#  Model Used

Linear Regression from Scikit-Learn.

The model predicts house price using numerical housing features.

---

#  Future Improvements

- Add feature scaling
- Add polynomial regression
- Add advanced feature engineering
- Deploy online (Streamlit Cloud)
- Add visualizations inside app



