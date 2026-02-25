# ============================================
# REAL ESTATE INVESTMENT ADVISOR PROJECT
# Optimized Version for Faster Loading
# ============================================

# ----------------------------
# 1. Import Libraries
# ----------------------------
import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, r2_score
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor

# ----------------------------
# 2. Load and Cache Dataset
# ----------------------------
@st.cache_data
def load_data():
    """Load dataset with caching"""
    df = pd.read_csv("india_housing_prices.csv")
    return df

@st.cache_resource
def get_preprocessed_data():
    """Load, preprocess, and train models - cached at resource level"""
    # Load data
    df = pd.read_csv("india_housing_prices.csv")
    
    # Preprocess
    df = df.drop_duplicates()
    for col in df.columns:
        if df[col].dtype == "object":
            df[col].fillna(df[col].mode()[0], inplace=True)
        else:
            df[col].fillna(df[col].median(), inplace=True)
    
    df['Parking_Space'] = df['Parking_Space'].map({'Yes': 1, 'No': 0})
    df['Security'] = df['Security'].map({'Yes': 1, 'No': 0})
    df["Age_of_Property"] = 2025 - df["Year_Built"]
    df["Price_per_SqFt"] = (df["Price_in_Lakhs"] * 100000) / df["Size_in_SqFt"]
    
    # Create targets
    r = 0.08
    t = 5
    df["Future_Price_5Y"] = df["Price_in_Lakhs"] * ((1+r)**t)
    median_price = df["Price_per_SqFt"].median()
    df["Good_Investment"] = np.where(df["Price_per_SqFt"] <= median_price, 1, 0)
    
    # Features
    features = [
        "BHK", "Size_in_SqFt", "Price_in_Lakhs", "Age_of_Property",
        "Nearby_Schools", "Nearby_Hospitals", "Parking_Space"
    ]
    
    X = df[features]
    y_class = df["Good_Investment"]
    y_reg = df["Future_Price_5Y"]
    
    # Split
    X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
        X, y_class, test_size=0.2, random_state=42
    )
    X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(
        X, y_reg, test_size=0.2, random_state=42
    )
    
    # Scale
    scaler = StandardScaler()
    X_train_c = scaler.fit_transform(X_train_c)
    X_test_c = scaler.transform(X_test_c)
    X_train_r = scaler.fit_transform(X_train_r)
    X_test_r = scaler.transform(X_test_r)
    
    # Train Classification (reduced estimators for speed)
    clf = RandomForestClassifier(n_estimators=50, random_state=42, n_jobs=-1)
    clf.fit(X_train_c, y_train_c)
    y_pred_c = clf.predict(X_test_c)
    acc = accuracy_score(y_test_c, y_pred_c)
    
    # Train Regression (reduced estimators for speed)
    reg = RandomForestRegressor(n_estimators=50, random_state=42, n_jobs=-1)
    reg.fit(X_train_r, y_train_r)
    y_pred_r = reg.predict(X_test_r)
    r2 = r2_score(y_test_r, y_pred_r)
    
    return df, clf, reg, scaler, acc, r2, features

# Load everything with caching
df, clf, reg, scaler, acc, r2, features = get_preprocessed_data()

# Create sample for faster visualizations
df_sample = df.sample(n=10000, random_state=42)

# ----------------------------
# 3. Streamlit App UI
# ----------------------------
def main():
    # Page config
    st.set_page_config(
        page_title="🏠 Real Estate Investment Advisor",
        page_icon="🏠",
        layout="wide"
    )
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main {background-color: #f5f5f5;}
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 12px;
        border: none;
        border-radius: 5px;
        font-size: 16px;
    }
    .stButton>button:hover {background-color: #45a049;}
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.title("🏠 Real Estate Investment Advisor")
    st.markdown("---")
    
    # Create two columns for layout
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📍 Property Location")
        
        # City selection - use cached unique values
        cities = sorted(df['City'].unique().tolist())
        selected_city = st.selectbox("Select City", cities, index=0, key="select_city")
        
        # Filter localities based on city
        localities = sorted(df[df['City'] == selected_city]['Locality'].unique().tolist())
        selected_locality = st.selectbox("Select Locality", localities, index=0, key="select_locality")
        
        # Property Type
        property_types = sorted(df['Property_Type'].unique().tolist())
        selected_property_type = st.selectbox("Property Type", property_types, key="select_property_type")
        
        st.markdown("---")
        st.subheader("🏠 Property Details")
        
        # BHK
        bhk = st.slider("Select BHK (Bedrooms)", 1, 6, 2, key="slider_bhk")
        
        # Size in SqFt
        size = st.number_input("Size (SqFt)", min_value=100, max_value=10000, value=1000, step=50, key="input_size")
        
        # Price
        price = st.number_input("Current Price (Lakhs)", min_value=1.0, max_value=1000.0, value=50.0, step=1.0, key="input_price")
        
        # Age of Property
        age = st.slider("Age of Property (Years)", 0, 50, 5, key="slider_age")
        
        st.markdown("---")
        st.subheader("🏪 Nearby Amenities")
        
        # Nearby Schools
        schools = st.slider("Nearby Schools (0-10)", 0, 10, 3, key="slider_schools")
        
        # Nearby Hospitals
        hospitals = st.slider("Nearby Hospitals (0-10)", 0, 10, 2, key="slider_hospitals")
        
        # Parking Space
        parking = st.slider("Parking Spaces", 0, 5, 1, key="slider_parking")
        
        # Public Transport
        transport_options = ["Low", "Medium", "High"]
        transport = st.selectbox("Public Transport Accessibility", transport_options, key="select_transport")
        
        # Security
        security = st.checkbox("Security Available", key="checkbox_security")
        
        st.markdown("---")
        
        # Predict button
        if st.button("🔮 Predict Investment", key="btn_predict"):
            # Create input array
            input_data = np.array([[bhk, size, price, age, schools, hospitals, parking]])
            input_scaled = scaler.transform(input_data)
            
            # Make predictions
            invest = clf.predict(input_scaled)[0]
            future_price = reg.predict(input_scaled)[0]
            
            # Show results
            st.markdown("---")
            st.subheader("📊 Results")
            
            if invest == 1:
                st.success("✅ This Property is a GOOD Investment!")
            else:
                st.error("❌ This Property is NOT a Good Investment")
            
            # Price prediction
            price_increase = future_price - price
            price_increase_pct = (price_increase / price) * 100
            
            col_res1, col_res2 = st.columns(2)
            with col_res1:
                st.metric("Estimated Price after 5 Years", f"₹{round(future_price, 2)} Lakhs")
            with col_res2:
                st.metric("Expected Price Increase", f"+₹{round(price_increase, 2)} Lakhs ({round(price_increase_pct, 1)}%)")
            
            # Additional insights
            st.markdown("### 💡 Investment Insights")
            
            # Price per SqFt
            price_per_sqft = (price * 100000) / size
            median_pps = df["Price_per_SqFt"].median()
            
            if price_per_sqft < median_pps:
                st.info(f"📉 Price per SqFt (₹{round(price_per_sqft)}) is below median (₹{round(median_pps)}), which is good for investment!")
            else:
                st.warning(f"📈 Price per SqFt (₹{round(price_per_sqft)}) is above median (₹{round(median_pps)}), consider negotiating.")
    
    with col2:
        st.subheader("📈 Model Performance")
        
        # Model metrics
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        
        col_met1, col_met2 = st.columns(2)
        with col_met1:
            st.metric("Classification Accuracy", f"{round(acc * 100, 2)}%")
        with col_met2:
            st.metric("Regression R² Score", f"{round(r2, 4)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Feature Importance
        st.markdown("### 🔍 Feature Importance")
        
        # Get feature importances
        feature_importance = pd.DataFrame({
            'Feature': features,
            'Importance': clf.feature_importances_
        }).sort_values('Importance', ascending=True)
        
        # Create bar chart - use cached sample data
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(feature_importance['Feature'], feature_importance['Importance'], color='steelblue')
        ax.set_xlabel('Importance')
        ax.set_title('Feature Importance for Investment Prediction')
        st.pyplot(fig)
        
        # Dataset info
        st.markdown("### 📁 Dataset Information")
        st.write(f"Total Properties: {len(df):,}")
        st.write(f"Cities Covered: {df['City'].nunique()}")
        st.write(f"Property Types: {df['Property_Type'].nunique()}")
        
        # Show data sample
        with st.expander("View Sample Data"):
            st.dataframe(df_sample[features + ['Good_Investment', 'Future_Price_5Y']].head(10))
        
        # Price distribution - use sample for speed
        st.markdown("### 💰 Price Distribution")
        fig2, ax2 = plt.subplots(figsize=(10, 4))
        ax2.hist(df_sample['Price_in_Lakhs'], bins=30, color='steelblue', edgecolor='black')
        ax2.set_xlabel('Price (Lakhs)')
        ax2.set_ylabel('Frequency')
        ax2.set_title('Distribution of Property Prices (Sample)')
        st.pyplot(fig2)

if __name__ == "__main__":
    main()
