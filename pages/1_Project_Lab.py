import streamlit as st

st.set_page_config(initial_sidebar_state="expanded",page_title="Project Lab | Muhammad Rafique", page_icon="✦", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700&family=Manrope:wght@600;700;800&display=swap');
.stApp{background:radial-gradient(ellipse at 80% 0%,rgba(39,189,138,.17),transparent 30%),#0b1110;color:#f3f6ef;font-family:'DM Sans',sans-serif}
.block-container{max-width:1100px;padding-top:2rem}
h1,h2,h3{font-family:Manrope,sans-serif;color:#f3f6ef}\n[data-testid="stSidebar"]{background:linear-gradient(180deg,#111d19,#0c1412);border-right:1px solid rgba(179,220,198,.15)}\n[data-testid="stSidebar"] a{color:#c3d9cb!important;text-decoration:none!important}
p{color:#aab9ae;line-height:1.75}
.kicker{color:#73e0b2;font-size:10px;font-weight:800;letter-spacing:.2em;text-transform:uppercase}
.panel{padding:22px;border:1px solid rgba(179,220,198,.15);border-radius:20px;background:linear-gradient(145deg,#192a22,#0f1915);margin:10px 0}
.flow{display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;padding:20px;border:1px solid rgba(179,220,198,.15);border-radius:16px;background:#121d1a}
.flow span{padding:10px 13px;border:1px solid rgba(115,224,178,.2);border-radius:10px;background:#20352b;color:#e3eaff;font-size:11px;font-weight:700}
.flow b{color:#73e0b2}
a{color:#f1c77a}
div[data-testid="stSelectbox"]>div>div{background:#141d37;color:white}
</style>
""",unsafe_allow_html=True)
with st.sidebar:
    st.markdown('<div style="font:800 21px Manrope;color:#f3f6ef">MR<span style="color:#73e0b2">.</span></div><div style="font-size:9px;letter-spacing:.2em;color:#9db6a5;margin:2px 0 18px">PORTFOLIO / NAVIGATION</div>',unsafe_allow_html=True)
    st.page_link("main.py",label="⌂ Portfolio Home")
    st.page_link("pages/1_Project_Lab.py",label="✦ Project Lab")\n    st.page_link("pages/2_GitHub_Showcase.py",label="⌘ GitHub Showcase")
    st.markdown("---")
    st.markdown('<a href="https://github.com/MuhammadRafiq215" target="_blank">GitHub ↗</a><br><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LinkedIn ↗</a>',unsafe_allow_html=True)

GITHUB="https://github.com/MuhammadRafiq215"
st.markdown('<div class="kicker">Portfolio / Deep dives</div>',unsafe_allow_html=True)
st.title("Project Lab")
st.write("A closer look at selected builds: the problem space, the tools involved and simplified system flows. These are portfolio-level summaries, not substitutes for source-code documentation.")
items={
"EduBridge AI":{
"kind":"AI · Education technology · Live",
"summary":"An AI-supported learning platform designed to bring subject-focused help, learning navigation and research tools into one student-facing experience.",
"stack":"Python · Streamlit · Supabase · AI services · external data APIs",
"flow":["Learner","Streamlit interface","Learning modules","AI / data services","Supabase"],
"url":"https://educationbridge-ai.streamlit.app/",
"repo":GITHUB+"?tab=repositories",
"notes":["Student-facing education experience","Subject and learning-oriented navigation","Research-oriented tools and external data integration","Supabase used for authentication and profile-related storage"]
},
"Thor-Dataflow":{
"kind":"Data workflows · Live application",
"summary":"A data workflow application centred on uploading structured files, analysing datasets and presenting useful outputs.",
"stack":"Python · data processing · analytics",
"flow":["Dataset upload","Input checks","Data processing","Analysis","Report / output"],
"url":"https://muhammadrafique.pythonanywhere.com/",
"repo":GITHUB+"?tab=repositories",
"notes":["Dataset upload and analysis workflow","Designed around practical data handling","A live application is available at the linked deployment"]
},
"Student Management System":{
"kind":"Application development · Live",
"summary":"A student management solution intended to organize student information and support common academic administration workflows.",
"stack":"Python · Flask / Streamlit deployment · SQLAlchemy",
"flow":["User","Application interface","Student records","Database layer","Management views"],
"url":"https://student-manaagement-system.streamlit.app/",
"repo":GITHUB+"?tab=repositories",
"notes":["Student information management","Python-based application development","SQLAlchemy used in the project implementation"]
},
"FastAPI CSV Data Pipeline":{
"kind":"Backend · Data processing",
"summary":"A backend data-processing project tested with a dataset of 38,964 rows and 22 columns.",
"stack":"Python · FastAPI · Pandas · REST API",
"flow":["CSV input","API endpoint","Validation","Pandas processing","Structured response"],
"url":None,
"repo":GITHUB+"?tab=repositories",
"notes":["Demonstrates API-oriented data processing","Test dataset size: 38,964 rows × 22 columns","Repository and implementation details can be explored through GitHub"]
},
"Machine-learning experiments":{
"kind":"Data science · Machine learning",
"summary":"A collection of learning projects covering used-car analysis, employee attrition prediction, Iris classification and other structured-data exercises.",
"stack":"Python · Pandas · NumPy · Scikit-learn",
"flow":["Dataset","Cleaning","Feature preparation","Model training","Evaluation"],
"url":None,
"repo":GITHUB+"?tab=repositories",
"notes":["Used-car dataset analysis and model training","Employee attrition prediction experiment","Iris flower classification","Car classification and Gold dataset analysis"]
}
}
choice=st.selectbox("Choose a project",list(items.keys()))
item=items[choice]
st.markdown(f'<div class="kicker">{item["kind"]}</div>',unsafe_allow_html=True)
st.header(choice)
st.write(item["summary"])
st.markdown(f'<div class="panel"><b>Technology</b><p>{item["stack"]}</p></div>',unsafe_allow_html=True)
st.subheader("Simplified system flow")
flow="".join(f'<span>{step}</span>'+("<b>→</b>" if i<len(item["flow"])-1 else "") for i,step in enumerate(item["flow"]))
st.markdown(f'<div class="flow">{flow}</div>',unsafe_allow_html=True)
st.subheader("Project notes")
for note in item["notes"]:
    st.markdown(f"- {note}")
if item["url"]:
    st.link_button("Open live application",item["url"])
st.link_button("Explore GitHub repositories",item["repo"])
st.caption("Architecture views are simplified explanatory diagrams. They do not imply unverified infrastructure, deployment details or performance claims.")
