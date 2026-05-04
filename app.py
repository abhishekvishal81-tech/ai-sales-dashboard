import streamlit as st
import pandas as pd
import datetime

st.title("AI Lead Scoring Dashboard")

# Input form
st.header("Enter Customer Details")

name = st.text_input("Customer Name")
product = st.text_input("Product Interest")
budget = st.number_input("Budget", min_value=0)
urgency = st.selectbox("Urgency", ["Low", "Medium", "High"])

# Lead scoring logic
def calculate_score(budget, urgency, product):
    score = 0
    
    if budget > 50000:
        score += 30
    elif budget > 20000:
        score += 20
    
    if urgency == "High":
        score += 40
    elif urgency == "Medium":
        score += 20
    
    if product != "":
        score += 20
    
    if score >= 80:
        status = "Hot Lead"
    elif score >= 50:
        status = "Warm Lead"
    else:
        status = "Cold Lead"
    
    return score, status

# Submit button
if st.button("Submit"):
    score, status = calculate_score(budget, urgency, product)
    
    st.success(f"Lead Score: {score} ({status})")
    
    # Save to CSV
    data = {
        "Time": [datetime.datetime.now()],
        "Name": [name],
        "Product": [product],
        "Budget": [budget],
        "Urgency": [urgency],
        "Score": [score],
        "Status": [status]
    }
    
    df = pd.DataFrame(data)
    
    try:
        df.to_csv("data.csv", mode='a', header=False, index=False)
    except:
        df.to_csv("data.csv", index=False)

# Dashboard view
st.header("Leads Data")

try:
    df = pd.read_csv("data.csv")
    st.dataframe(df)

    st.subheader("Lead Distribution")
    st.bar_chart(df["Status"].value_counts())
except:
    st.write("No data available yet.")