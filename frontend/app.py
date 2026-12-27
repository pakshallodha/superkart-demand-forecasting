import streamlit as st
import requests
import pandas as pd
import io

# Configure page title
st.set_page_config(page_title="SuperKart Sales Predictor", layout="wide")

st.title("🛒 SuperKart Demand & Sales Forecasting System")
st.write("Real-time prediction portal powered by our Tuned Random Forest Regressor model API.")

# Define backend API endpoints
BACKEND_URL = "http://backend-api:7860"

tab1, tab2 = st.tabs(["Single Product Prediction", "Batch Forecast (CSV)"])

with tab1:
    st.subheader("Enter Product and Store Details")
    col1, col2 = st.columns(2)

    with col1:
        product_weight = st.number_input("Product Weight", min_value=0.0, value=12.5)
        sugar_content = st.selectbox("Product Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
        allocated_area = st.number_input("Product Allocated Area (Fraction)", min_value=0.00, max_value=1.00, value=0.03, step=0.01)
        mrp = st.number_input("Product Maximum Retail Price (MRP)", min_value=0.0, value=120.0)
        product_category = st.selectbox("Product Type Category", ["Perishables", "Non Perishables"])

    with col2:
        store_size = st.selectbox("Store Size", ["Small", "Medium", "High"])
        city_type = st.selectbox("Store Location City Type", ["Tier 1", "Tier 2", "Tier 3"])
        store_type = st.selectbox("Store Type", ["Supermarket Type1", "Supermarket Type2", "Supermarket Type3", "Departmental Store", "Food Mart"])
        product_id_char = st.selectbox("Product Identifier Code", ["FD", "DR", "NC"])
        store_age = st.number_input("Store Age (Years)", min_value=0, value=15)

    if st.button("Predict Single Item Sales"):
        payload = {
            "Product_Weight": product_weight,
            "Product_Sugar_Content": sugar_content,
            "Product_Allocated_Area": allocated_area,
            "Product_MRP": mrp,
            "Store_Size": store_size,
            "Store_Location_City_Type": city_type,
            "Store_Type": store_type,
            "Product_Id_char": product_id_char,
            "Store_Age_Years": store_age,
            "Product_Type_Category": product_category
        }
        try:
            response = requests.post(f"{BACKEND_URL}/v1/predict", json=payload)
            if response.status_code == 200:
                result = response.json()
                st.success(f"🎯 Predicted Sales Total: ${result['Sales']:.2f}")
            else:
                st.error(f"Error from backend server: Code {response.status_code}")
        except Exception as e:
            st.error(f"Could not connect to the backend server. Detailed error: {e}")

with tab2:
    st.subheader("Upload CSV File for Batch Sales Forecasts")
    uploaded_file = st.file_file = st.file_uploader("Choose a CSV file", type="csv")

    if uploaded_file is not None:
        # Read data preview
        preview_df = pd.read_csv(uploaded_file)
        st.dataframe(preview_df.head())

        if st.button("Generate Batch Predictions"):
            uploaded_file.seek(0)
            files = {'file': uploaded_file.getvalue()}
            try:
                response = requests.post(f"{BACKEND_URL}/v1/predictbatch", files={'file': ('batch.csv', uploaded_file.getvalue(), 'text/csv')})
                if response.status_code == 200:
                    predictions_dict = response.json()
                    pred_list = [predictions_dict[str(i)] for i in range(len(preview_df))]
                    preview_df['Predicted_Sales'] = pred_list
                    st.success("🎉 Batch Forecasting completed successfully!")
                    st.dataframe(preview_df)
                else:
                    st.error(f"Error during batch forecast: {response.status_code}")
            except Exception as e:
                st.error(f"Failed to connect to backend server. Error: {e}")
