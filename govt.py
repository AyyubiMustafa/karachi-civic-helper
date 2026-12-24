import streamlit as st
from admin import show_dashboard
st.title("Government Admin")
email=st.text_input("Govt Email"); password=st.text_input("Password",type="password")
if st.button("Govt Login"):
 if email=="admin@karachi.pk": st.success("Welcome Govt"); show_dashboard(st.session_state.get("reports",[]))
 else: st.error("Only govt")
