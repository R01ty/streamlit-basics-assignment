# sales_app.py

import streamlit as st
import pandas as pd

# Title and subheader
st.title("Sales Summary Dashboard")
st.subheader("Interactive view of sales by product category")

# Hardcoded DataFrame
data = {
    "Product": ["Laptop", "Smartphone", "Tablet", "Headphones", "Monitor"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Electronics"],
    "Sales": [1200, 800, 400, 150, 300]
}

df = pd.DataFrame(data)

# Sidebar filter
category_options = df["Category"].unique()
selected_category = st.sidebar.selectbox("Select Category", category_options)

# Filter the DataFrame based on selection
filtered_df = df[df["Category"] == selected_category]

# Display filtered data
st.dataframe(filtered_df)

# Line chart of Sales for selected category
st.line_chart(filtered_df.set_index("Product")["Sales"])
