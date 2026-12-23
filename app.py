from pathlib import Path
import os
import pandas as pd
import streamlit as st
from lead_model import add_lead, records, seed_demo, csv_export, STATUSES, URGENCIES

st.set_page_config(page_title="AI Sales Dashboard", page_icon="📊", layout="wide")
st.title("AI Sales Dashboard")
st.caption("Lead qualification • Sales pipeline analytics • Local-only prototype")
st.info("Transparent rules, not a trained AI model. Use sample data for public demos. Customer information stays on this device.")
mode = st.sidebar.radio("Workspace", ["Demo workspace", "Private leads"])
root=Path(os.environ.get("AI_SALES_DATA_DIR",str(Path(__file__).parent / "runtime")))
path=root / ("demo_leads.sqlite3" if mode=="Demo workspace" else "private_leads.sqlite3")
if mode=="Demo workspace":
    seed_demo(path)
    st.sidebar.caption("Fictional examples; do not enter real customer details here.")
else:
    st.sidebar.caption("Local private storage. Authentication and multi-user security are not implemented.")
with st.form("lead_" + mode, clear_on_submit=True):
    st.subheader("Add a lead")
    left,right=st.columns(2)
    with left:
        name=st.text_input("Customer / prospect name",max_chars=100,key="name_"+mode)
        product=st.text_input("Product interest",max_chars=100,key="product_"+mode)
    with right:
        budget=st.number_input("Budget (INR)",min_value=0.0,max_value=1e10,step=1000.0,format="%.2f",key="budget_"+mode)
        urgency=st.selectbox("Urgency",URGENCIES,key="urgency_"+mode)
    submitted=st.form_submit_button("Score & save lead",type="primary")
    if submitted:
        try:
            score,status=add_lead(path,name,product,budget,urgency)
            st.success(f"Saved: {score}/90 — {status}")
        except ValueError as exc:
            st.error(str(exc))

rows=records(path)
st.divider()
st.subheader("Pipeline overview")
c1,c2,c3,c4=st.columns(4)
c1.metric("Total leads",len(rows))
c2.metric("Hot leads",sum(r["status"]=="Hot Lead" for r in rows))
c3.metric("Total stated budget",f"₹{sum(r['budget'] for r in rows):,.0f}")
c4.metric("Average lead score",f"{sum(r['score'] for r in rows)/len(rows):.1f}/90" if rows else "—")
if rows:
    summary=pd.DataFrame([{"Status":s,"Leads":sum(r["status"]==s for r in rows)} for s in STATUSES]).set_index("Status")
    st.bar_chart(summary)
else:
    st.info("No leads yet. Add a lead to start.")

st.subheader("Lead register")
col1,col2=st.columns(2)
with col1:
    filter_status=st.multiselect("Filter by status",STATUSES,default=list(STATUSES))
with col2:
    search=st.text_input("Search names or products").strip().casefold()
filtered=[r for r in rows if r["status"] in filter_status and (not search or search in (r["name"]+" "+r["product"]).casefold())]
st.dataframe(pd.DataFrame(filtered,columns=["id","time","name","product","budget","urgency","score","status"]),width="stretch",hide_index=True)
st.download_button("Export filtered leads as CSV",csv_export(filtered),file_name="sales-leads.csv",mime="text/csv")
with st.expander("How scoring works"):
    st.markdown("**Budget:** above INR 50,000 = 30; above INR 20,000 = 20. **Urgency:** High = 40, Medium = 20. **Product interest:** 20. Hot ≥ 80; Warm ≥ 50; otherwise Cold. Maximum 90. Budget is not revenue.")
