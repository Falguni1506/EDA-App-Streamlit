#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
import pandas as pd
import numpy as np


# In[9]:


st.set_page_config(page_title="EDA & Preprocessing App", layout="wide")

st.title("📊 Exploratory Data Analysis & Preprocessing App")
st.write(
    "Upload a CSV file to explore the dataset, understand its structure, "
    "and apply basic preprocessing steps."
)

# -------------------------
# File Upload
# -------------------------
uploaded_file = st.file_uploader("📂 Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # -------------------------
    # Dataset Overview
    # -------------------------
    st.subheader("🔍 Dataset Overview")

    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Total Missing Values", int(df.isnull().sum().sum()))

    st.write("### Preview of Data")
    st.dataframe(df.head())

    # -------------------------
    # Column Information
    # -------------------------
    st.subheader("🧾 Column Information")

    column_info = pd.DataFrame({
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum(),
        "Unique Values": df.nunique()
    })

    st.dataframe(column_info)

    # -------------------------
    # Numerical vs Categorical
    # -------------------------
    st.subheader("🧮 Column Type Summary")

    numerical_cols = df.select_dtypes(include=["int64", "float64"]).columns.tolist()
    categorical_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()

    c1, c2 = st.columns(2)
    c1.metric("🔢 Numerical Columns", len(numerical_cols))
    c2.metric("🔤 Categorical Columns", len(categorical_cols))

    with st.expander("View Numerical Columns"):
        st.write(numerical_cols)

    with st.expander("View Categorical Columns"):
        st.write(categorical_cols)

    # -------------------------
    # Column-wise Analysis
    # -------------------------
    st.subheader("📌 Column-wise Analysis")

    selected_column = st.selectbox("Select a column", df.columns)

    if pd.api.types.is_numeric_dtype(df[selected_column]):
        st.write("### Summary Statistics")
        st.dataframe(df[selected_column].describe())

    else:
        st.write("### Value Counts")
        st.dataframe(df[selected_column].value_counts())

    # -------------------------
    # Preprocessing Section
    # -------------------------
    st.subheader("🧹 Preprocessing Options")

    cleaned_df = df.copy()

    missing_option = st.radio(
        "Handle missing values by:",
        (
            "Do nothing",
            "Drop rows with missing values",
            "Fill numerical with mean & categorical with mode"
        )
    )

    if missing_option == "Drop rows with missing values":
        cleaned_df = cleaned_df.dropna()

    elif missing_option == "Fill numerical with mean & categorical with mode":
        for col in numerical_cols:
            cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mean())
        for col in categorical_cols:
            cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])

    st.write("### ✅ Cleaned Data Preview")
    st.dataframe(cleaned_df.head())

    # -------------------------
    # Download Cleaned Data
    # -------------------------
    st.subheader("⬇️ Download Cleaned Dataset")

    csv = cleaned_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Cleaned CSV",
        data=csv,
        file_name="cleaned_dataset.csv",
        mime="text/csv"
    )

else:
    st.info("👆 Upload a CSV file to start EDA and preprocessing")


# In[ ]:




