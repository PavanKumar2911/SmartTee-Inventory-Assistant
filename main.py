import streamlit as st
from langchain_helper import run_sql_question
import pandas as pd

st.set_page_config(page_title="SmartTee Inventory AI", page_icon="👕", layout="centered")

st.title("👕 SmartTee Inventory Assistant")
st.markdown("Ask questions about stock, prices, and discounts in plain English.")

with st.sidebar:
    st.header("How to use")
    st.info("""
    1. Type a question in the box (e.g., 'How many total white t shirts are there?').
    2. The AI will summarize the answer.
    3. View the detailed data table below the answer.
    """)
    st.subheader("Example Questions:")
    st.write("- 'Which brand has the highest stock?'")
    st.write("- 'Which brand has the highest discount?'")
    st.write("- 'How much revenue will Levi's generate after discounts?'")

question = st.text_input("Ask about the inventory:", placeholder="e.g. Total stock of small t-shirts")

if question:
    with st.spinner("Consulting the database..."):
        sql, df, answer = run_sql_question(question)

        if answer == "QUOTA_ERROR":
            st.error(
                "🌟 **Daily Limit Reached:** Our free AI has answered its maximum questions for today. Please check back tomorrow afternoon!")
        elif df is None:
            st.warning(answer)
        else:
            st.subheader("Response")
            st.success(answer)

            if not df.empty:
                st.subheader("Inventory Records")
                df.index = df.index + 1
                formatted_df = df.copy()
                for col in formatted_df.columns:
                    if 'price' in col.lower() or 'value' in col.lower() or 'revenue' in col.lower():
                        formatted_df[col] = formatted_df[col].apply(
                            lambda x: f"${x:,.2f}" if pd.notnull(x) else "$0.00")
                    if 'discount' in col.lower():
                        formatted_df[col] = formatted_df[col].apply(lambda x: f"{x}%" if pd.notnull(x) else "0%")

                st.dataframe(formatted_df, use_container_width=True)