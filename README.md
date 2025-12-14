# Bengaluru House Price Predictor

A Streamlit web application for predicting house prices in Bengaluru based on location, size, and amenities.

## Features

- 🏠 Interactive UI for house price prediction
- 📊 Real-time predictions using Ridge Regression model
- 📍 Multiple locations across Bengaluru
- 💰 Price per square foot calculation
- 📈 Dataset statistics and sample data viewer

## Installation

1. Clone the repository or navigate to the project folder:
```bash
cd "C:\Users\patil\Desktop\projects\House price prediction"
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the App Locally

Run the Streamlit app with:
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## Deployment

### Deploy to Streamlit Cloud

1. Push your code to GitHub (make sure to include `app.py`, `requirements.txt`, `Cleaned_data.csv`, and `RidgeModel.pk1`)

2. Go to [share.streamlit.io](https://share.streamlit.io)

3. Sign in with GitHub

4. Click "New app" and select:
   - Repository: `DeepPatil22/Recussion`
   - Branch: `main`
   - Main file path: `app.py`

5. Click "Deploy"

### Alternative: Deploy to Other Platforms

- **Hugging Face Spaces**: Upload files and select Streamlit as the SDK
- **Railway/Render**: Connect GitHub repo and set build command to `pip install -r requirements.txt` and start command to `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`

## Files Required for Deployment

- `app.py` - Main Streamlit application
- `requirements.txt` - Python dependencies
- `Cleaned_data.csv` - Dataset with location information
- `RidgeModel.pk1` - Trained model file

## Model Information

The prediction model uses Ridge Regression trained on Bengaluru housing data with the following features:
- Location (categorical)
- Total square feet (numerical)
- Number of bathrooms (numerical)
- Number of BHK (numerical)

## Usage

1. Select a location from the dropdown
2. Enter the number of BHK (bedrooms)
3. Enter total square feet
4. Enter number of bathrooms
5. Click "Predict Price" to get the estimated price

## Notes

- Make sure all required files are in the same directory
- The model file was trained with scikit-learn 1.4.1.post1
- For production deployment, consider using the same scikit-learn version to avoid compatibility warnings
