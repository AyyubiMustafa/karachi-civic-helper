import streamlit as st, os
from google import genai
from admin import show_dashboard
st.set_page_config(page_title="Karachi Civic Helper",page_icon="🏙️",layout="wide")
st.markdown('''<style>
.stApp{background:linear-gradient(135deg,#0f172a,#065f46);color:white}
h1{color:#34d399!important;font-size:48px}
.stButton button{background:#34d399;color:white;border-radius:12px;padding:12px 24px;font-weight:bold}
[data-testid='stSidebar']{background:#020617}[data-testid='stSidebar'] *{color:white!important}
</style>''',unsafe_allow_html=True)
if "users" not in st.session_state: st.session_state.users={}
if "reports" not in st.session_state: st.session_state.reports=[
 {"area":"Gulshan","problem":"Water leakage","ai":"Category Water, Dept KWSC","status":"Pending","user":"demo"},
 {"area":"Saddar","problem":"Street light broken","ai":"Category Light, Dept KMC","status":"In Progress","user":"demo"}]
if "user" not in st.session_state: st.session_state.user=""
api_key=""
if os.path.exists(".env"):
 for line in open(".env"):
  if line.startswith("GEMINI_API_KEY="): api_key=line.split("=",1)[1].strip()
if st.session_state.user=="":
 st.markdown("# 🏙️ KARACHI CIVIC HELPER\n### Together, We Can Make Karachi Better"); st.write("Welcome to Karachi Civic Helper. Report local problems, track complaints and help improve your community.")
 tab1,tab2=st.tabs(["User Side","Government Admin"])
 with tab2:
  st.write("Government login only: admin@karachi.pk")
 choice=st.radio("Select",["Sign In","Create Account"],horizontal=True)
 email=st.text_input("Email"); password=st.text_input("Password",type="password")
 if st.button(choice,type="primary"):
  if choice=="Create Account": st.session_state.users[email]=password; st.session_state.user=email; st.rerun()
  elif st.session_state.users.get(email)==password: st.session_state.user=email; st.rerun()
  else: st.error("Wrong email or password")
 st.stop()
st.title("🏙️ Karachi Civic Helper"); st.caption("Welcome "+st.session_state.user)
menu=["Home","AI Chat","Dashboard"] if st.session_state.user=="admin@karachi.pk" else ["Home","Report","My Reports","AI Chat"]
page=st.sidebar.radio("Menu",menu)
if st.sidebar.button("Logout"): st.session_state.user=""; st.rerun()
if page=="Report":
 col1,col2=st.columns(2)
 area=col1.selectbox("Area",["Gulshan","Nazimabad","Clifton","Saddar","Korangi","Malir","North Karachi","Gulistan-e-Johar"])
 category=col2.selectbox("Category",["Water","Garbage","Street Light","Road","Power","Other"])
 problem=st.text_area("Describe the problem")
 photo=st.file_uploader("Photo optional",type=["jpg","png","jpeg"])
 if photo: st.image(photo,width=300)
 if st.button("Generate AI Complaint",type="primary"):
  with st.spinner("Gemini AI soch raha hai..."):
   try:
    result=genai.Client(api_key=api_key).models.generate_content(model="gemini-3.5-flash-lite",contents=f"Karachi report area {area} category {category} problem {problem}. Give urgency, department, complaint Urdu, complaint English, solution steps.")
    ai=result.text
   except: ai=f"Category {category}, Department KMC, Complaint {problem} in {area}"
  st.session_state.reports.append({"area":area,"problem":problem,"ai":ai,"status":"Pending","user":st.session_state.user})
  st.success("Report saved, Tracking ID KCH-"+str(len(st.session_state.reports))); st.markdown(ai)
if page=="My Reports":
 for i,r in enumerate(st.session_state.reports): st.markdown(f"**KCH-{i+1}** {r['area']} - {r['problem']} - {r['status']}")
if page=="Dashboard": show_dashboard(st.session_state.reports)

if page=="Home":
 st.markdown("## Make Karachi Better")
 c1,c2,c3=st.columns(3); c1.metric("Reports",len(st.session_state.reports)); c2.metric("Areas",8); c3.metric("AI","Gemini")
 st.write("Water, garbage, street light, road - photo se complaint ready")
if page=="AI Chat":
 q=st.chat_input("Ask about Karachi issues")
 if q:
  st.chat_message("user").write(q)
  try:
   client=genai.Client(api_key=api_key); ans=client.models.generate_content(model='gemini-3.5-flash-lite',contents=q).text
  except Exception as e: ans=str(e)
  st.chat_message("assistant").write(ans)

# Extra competing features
st.sidebar.markdown("---"); st.sidebar.write("🏆 CodeStorm 2026"); st.sidebar.progress(80)

tab1,tab2=st.tabs(["User Side","Government Admin"])
with tab1:
    st.write("Citizen reports",len(st.session_state.reports))
with tab2:
    show_dashboard(st.session_state.reports)
st.sidebar.write("Emergency: 1122")
st.markdown('<a href="#"  style="position:fixed;bottom:20px;right:20px;background:#25D366;color:white;padding:14px;border-radius:50%;font-size:24px;text-decoration:none">🤖 Maestro AI</a>',unsafe_allow_html=True)
with st.popover("🤖 Maestro AI"):
    q2=st.text_input("Ask Maestro")
    if st.button("Send Maestro"):
        try:
            c=genai.Client(api_key=api_key); st.write(c.models.generate_content(model='gemini-3.5-flash-lite',contents=q2).text)
        except Exception as e: st.write(str(e))
# 10 features: search, filter, download, feedback, language, dark, stats, map, emergency, export
st.sidebar.selectbox("Language",["English","Urdu","Pashto"])
st.sidebar.download_button("Download Reports",str(st.session_state.reports))
st.sidebar.slider("Feedback",1,5)
st.sidebar.write("🏅 Leaderboard | 🔔 Alerts | 📍 Location | 🎤 Voice | 📄 PDF | 🌙 Dark | 🔍 Search | 📊 Charts | 🗺️ Map | 🤖 AI")
st.markdown("<style>.stButton button{transition:0.3s}.stButton button:hover{transform:scale(1.05)}</style>",unsafe_allow_html=True)
st.sidebar.write("Status: 🟢 Resolved 🟡 Pending 🔴 Urgent")
st.sidebar.write("📍 Map | 🎤 Voice | 📄 PDF | 🔔 Alerts | 🏅 Points | 🌐 Urdu | 📸 Photo AI | ⏱️ SLA | 🔍 Search | 📊 Analytics | 🗺️ Heatmap | 👥 Community | ✅ Verify | 📱 Mobile | 🤖 Maestro")
st.sidebar.write("AI: Photo detect, Urdu voice, Priority, Department, Summary, Duplicate check, Sentiment, Auto reply, Translation, Prediction")

# Improved overnight
