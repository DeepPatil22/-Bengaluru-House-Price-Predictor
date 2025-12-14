import numpy as np
import pandas as pd
import streamlit as st
import pickle


# Page configuration
st.set_page_config(
    page_title="Bengaluru House Price Predictor",
    page_icon="🏠",
    layout="wide"
)

# Load data and model
@st.cache_data
def load_data():
    data = pd.read_csv('Cleaned_data.csv')
    return data

@st.cache_resource
def load_model():
    pipe = pickle.load(open("RidgeModel.pk1", "rb"))
    return pipe

# Load resources
data = load_data()
pipe = load_model()

# Get unique locations
locations = sorted(data['location'].unique())

# App title and description
st.title("🏠 Bengaluru House Price Predictor")
st.markdown("### Predict house prices based on location, size, and amenities")

# Create two columns for better layout
col1, col2 = st.columns(2)

with col1:
    # Location selection
    location = st.selectbox(
        "Select Location",
        options=locations,
        help="Choose the location of the property"
    )
    
    # BHK input
    bhk = st.number_input(
        "Number of BHK",
        min_value=1,
        max_value=10,
        value=2,
        step=1,
        help="Number of bedrooms"
    )

with col2:
    # Total square feet
    total_sqft = st.number_input(
        "Total Square Feet",
        min_value=300.0,
        max_value=10000.0,
        value=1000.0,
        step=50.0,
        help="Total area in square feet"
    )
    
    # Bathrooms
    bath = st.number_input(
        "Number of Bathrooms",
        min_value=1,
        max_value=10,
        value=2,
        step=1,
        help="Number of bathrooms"
    )

# Prediction button
if st.button("Predict Price", type="primary", use_container_width=True):
    # Create input dataframe
    input_data = pd.DataFrame(
        [[location, total_sqft, bath, bhk]],
        columns=['location', 'total_sqft', 'bath', 'BHK']
    )
    
    # Make prediction
    try:
        prediction = pipe.predict(input_data)[0] * 1e5
        
        # Display results
        st.success("### Prediction Successful!")
        st.metric(
            label="Estimated Price",
            value=f"₹ {prediction:,.2f}",
            help="Predicted price in Indian Rupees"
        )
        
        # Additional info
        price_per_sqft = prediction / total_sqft
        st.info(f"**Price per sq ft:** ₹ {price_per_sqft:,.2f}")
        
        # Display input summary
        with st.expander("View Input Summary"):
            st.write(f"**Location:** {location}")
            st.write(f"**BHK:** {bhk}")
            st.write(f"**Bathrooms:** {bath}")
            st.write(f"**Total Area:** {total_sqft} sq ft")
            
    except Exception as e:
        st.error(f"An error occurred during prediction: {str(e)}")

# Sidebar with additional information
with st.sidebar:
    st.header("About")
    st.info(
        """
        This app predicts house prices in Bengaluru based on:
        - **Location**: Area/locality
        - **Size**: Total square feet
        - **BHK**: Number of bedrooms
        - **Bathrooms**: Number of bathrooms
        
        The model uses Ridge Regression trained on Bengaluru housing data.
        """
    )
    
    st.header("Statistics")
    st.write(f"**Total Locations:** {len(locations)}")
    st.write(f"**Dataset Size:** {len(data)} properties")
    
    if st.checkbox("Show sample data"):
        st.dataframe(data.head(10), use_container_width=True)
