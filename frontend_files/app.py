import streamlit as st
import requests

st.set_page_config(
    page_title="SuperKart Sales Forecast",
    page_icon="SuperKart",
    layout="centered"
)

st.title("SuperKart Sales Forecast")

st.write("Enter the product and store details below to estimate product-store sales revenue.")

BACKEND_URL = "http://backend:7860/predict"

st.subheader("Product Information")

product_id = st.text_input("Product ID", value="FD6114")

product_weight = st.number_input("Product Weight", min_value=0.0, value=12.66)

product_sugar_content = st.selectbox(
    "Product Sugar Content",
    ["Low Sugar", "Regular", "No Sugar"]
)

product_allocated_area = st.number_input(
    "Product Allocated Area",
    min_value=0.0,
    max_value=1.0,
    value=0.05,
    format="%.3f"
)

product_type = st.selectbox(
    "Product Type",
    [
        "Baking Goods",
        "Bread",
        "Breakfast",
        "Canned",
        "Dairy",
        "Frozen Foods",
        "Fruits and Vegetables",
        "Health and Hygiene",
        "Hard Drinks",
        "Household",
        "Meat",
        "Others",
        "Seafood",
        "Snack Foods",
        "Soft Drinks",
        "Starchy Foods"
    ]
)

product_mrp = st.number_input("Product MRP", min_value=0.0, value=147.03)

st.subheader("Store Information")

store_id = st.selectbox(
    "Store ID",
    ["OUT001", "OUT002", "OUT003", "OUT004", "OUT005",
     "OUT006", "OUT007", "OUT008", "OUT009", "OUT010"]
)

store_establishment_year = st.selectbox(
    "Store Establishment Year",
    [1987, 1997, 1998, 1999, 2002, 2004, 2007, 2009]
)

store_size = st.selectbox("Store Size", ["Small", "Medium", "High"])

store_location_city_type = st.selectbox(
    "Store Location City Type",
    ["Tier 1", "Tier 2", "Tier 3"]
)

store_type = st.selectbox(
    "Store Type",
    [
        "Departmental Store",
        "Supermarket Type1",
        "Supermarket Type2",
        "Supermarket Type3",
        "Food Mart"
    ]
)

if st.button("Predict Sales", type="primary"):

    input_data = {
        "Product_Id": product_id,
        "Product_Weight": product_weight,
        "Product_Sugar_Content": product_sugar_content,
        "Product_Allocated_Area": product_allocated_area,
        "Product_Type": product_type,
        "Product_MRP": product_mrp,
        "Store_Id": store_id,
        "Store_Establishment_Year": store_establishment_year,
        "Store_Size": store_size,
        "Store_Location_City_Type": store_location_city_type,
        "Store_Type": store_type
    }

    try:

        response = requests.post(
            BACKEND_URL,
            json=input_data,
            timeout=30
        )

        if response.status_code == 200:

            result = response.json()
            predicted_sales = result["predicted_sales"]

            st.success(
                f"Predicted Sales Revenue: {predicted_sales:,.2f}"
            )

        else:

            st.error(f"Prediction failed: {response.text}")

    except requests.exceptions.RequestException as e:

        st.error(
            "Could not connect to the Flask backend. Please make sure the backend container is running."
        )

        st.write(str(e))