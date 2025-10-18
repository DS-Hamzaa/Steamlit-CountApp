import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re
from collections import Counter

st.set_page_config(page_title="Shopify Item Sales Dashboard", layout="wide")

st.title("🛍️ Shopify Sales Analysis Dashboard")

# Step 1: Upload CSV File
uploaded_file = st.file_uploader("Upload your Shopify CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.subheader("📄 Raw Data Preview")
    st.dataframe(df.head())

    # Function to extract item names and quantities
    def extract_items(order_list):
        item_counts = Counter()
        pattern = r"\[\s*(\d+)\s*x\s*([^\]]+)\]"
        for order in order_list:
            matches = re.findall(pattern, str(order))
            for qty, item in matches:
                item_counts[item.strip()] += int(qty)
        return item_counts

    # Extract and aggregate data
    order_data = df["ORDER_DETAIL"].dropna().tolist()
    sales_summary = extract_items(order_data)
    df_sales = pd.DataFrame(sales_summary.items(), columns=["Item Name", "Total Units Sold"])
    df_sales.sort_values(by="Total Units Sold", ascending=False, inplace=True)

    st.subheader("📊 Sales Summary")
    st.dataframe(df_sales)

    # Step 3: Visualization
    top_n = st.slider("Select Top N Items", 5, 50, 15)
    top_items = df_sales.head(top_n)

    st.subheader(f"🏆 Top {top_n} Best-Selling Items")

    fig, ax = plt.subplots(figsize=(12, 6))
    sns.barplot(data=top_items, x="Total Units Sold", y="Item Name", palette="coolwarm", ax=ax)
    ax.set_xlabel("Total Units Sold")
    ax.set_ylabel("Item Name")
    ax.set_title(f"Top {top_n} Best-Selling Items")
    st.pyplot(fig)

    # Option to download
    csv = df_sales.to_csv(index=False).encode('utf-8')
    st.download_button("⬇ Download Sales Summary CSV", data=csv, file_name="R4_summary.csv", mime="text/csv")

else:
    st.info("Please upload your Shopify order CSV file to begin analysis.")
