import pandas as pd, plotly.express as px
import streamlit as st
def show_dashboard(reports):
 st.header("Admin Dashboard - Department")
 c1,c2,c3=st.columns(3); c1.metric("Total",len(reports)); c2.metric("Pending",sum(1 for r in reports if r["status"]=="Pending")); c3.metric("Solved",sum(1 for r in reports if r["status"]=="Solved"))
 search=st.text_input("Search area/problem")
 for i,r in enumerate(reports):
  if search.lower() in (r["area"]+r["problem"]).lower():
   st.write(i+1,r["area"],r["problem"]); st.write(r["ai"])
   r["status"]=st.selectbox("Status",["Pending","In Progress","Solved"],key="s"+str(i))
 st.map(data=[{"lat":24.86,"lon":67.00},{"lat":24.90,"lon":67.08}])

 df=pd.DataFrame(reports); st.dataframe(df); st.plotly_chart(px.bar(df,x='area',color='status'))
