import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Expense Analyzer", layout="wide")
st.title("💰 PhonePe Expense Analyzer")

st.markdown("""
Upload apni **cleaned PhonePe CSV** (jo humne pehle parser se banayi thi — 
columns: `Date, Description, Type, Amount, Category`).
""")

uploaded_file = st.file_uploader("CSV upload karo", type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    df['Date'] = pd.to_datetime(df['Date'])

    st.subheader("📄 Raw Data")
    st.dataframe(df, use_container_width=True)

    # ---------------- Basic Summary ----------------
    debit = df[df['Type'] == 'DEBIT']
    credit = df[df['Type'] == 'CREDIT']

    total_spent = debit['Amount'].sum()
    total_received = credit['Amount'].sum()
    net = total_received - total_spent

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Kharcha (DEBIT)", f"₹{total_spent:,.0f}")
    col2.metric("Total Received (CREDIT)", f"₹{total_received:,.0f}")
    col3.metric("Net", f"₹{net:,.0f}")
    col4.metric("Total Transactions", len(df))

    # ---------------- Numpy Stats ----------------
    st.subheader("📊 Statistics (numpy)")
    amt = debit['Amount'].values
    s1, s2, s3, s4 = st.columns(4)
    s1.metric("Mean spend/txn", f"₹{np.mean(amt):.2f}")
    s2.metric("Median spend/txn", f"₹{np.median(amt):.2f}")
    s3.metric("Std Dev", f"₹{np.std(amt):.2f}")
    s4.metric("90th Percentile", f"₹{np.percentile(amt, 90):.2f}")
    st.caption("High Std Dev = spending bahut variable hai (kabhi chhota, kabhi bada transaction)")

    # ---------------- Category-wise Analysis ----------------
    st.subheader("🏷️ Category-wise Spending (DEBIT only)")
    cat_summary = (
        debit.groupby('Category')['Amount']
        .agg(Total_Spent='sum', Avg_Transaction='mean', Count='count')
        .sort_values('Total_Spent', ascending=False)
        .reset_index()
    )
    st.dataframe(cat_summary, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        fig_pie = px.pie(cat_summary, values='Total_Spent', names='Category',
                          title="Spending Share by Category")
        st.plotly_chart(fig_pie, use_container_width=True)
    with col_b:
        fig_bar = px.bar(cat_summary, x='Category', y='Total_Spent',
                          title="Total Spent per Category", text_auto='.2s')
        st.plotly_chart(fig_bar, use_container_width=True)

    # ---------------- Trend over time ----------------
    st.subheader("📈 Daily Spending Trend")
    daily = debit.groupby(debit['Date'].dt.date)['Amount'].sum().reset_index()
    daily.columns = ['Date', 'Amount']
    fig_line = px.line(daily, x='Date', y='Amount', markers=True)
    st.plotly_chart(fig_line, use_container_width=True)

    # ---------------- Month-wise ----------------
    st.subheader("🗓️ Month-wise Spending")
    monthly = debit.groupby(debit['Date'].dt.to_period('M'))['Amount'].sum()
    monthly.index = monthly.index.astype(str)
    st.bar_chart(monthly)

    # ---------------- Category filter ----------------
    st.subheader("🔍 Filter by Category")
    category_filter = st.selectbox("Category chuno", ['All'] + list(df['Category'].unique()))
    if category_filter != 'All':
        st.dataframe(df[df['Category'] == category_filter], use_container_width=True)

else:
    st.info("Shuru karne ke liye apni cleaned PhonePe CSV upload karo.")
