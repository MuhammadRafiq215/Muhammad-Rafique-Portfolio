from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
st.set_page_config(page_title="Project Lab | Muhammad Rafique", page_icon="✳", layout="wide", initial_sidebar_state="expanded")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
.stApp{background:#f6f3eb;color:#171923;font-family:'DM Sans',sans-serif}
.block-container{max-width:1180px;padding-top:1.5rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif;color:#171923;letter-spacing:-.05em}
p{color:#626675;line-height:1.75}
[data-testid="stSidebar"]{background:#171d32;border-right:1px solid #2b3452}
[data-testid="stSidebar"] a{color:#f7f4ec!important;text-decoration:none!important;font-weight:700}
[data-testid="stSidebar"] a:hover{color:#d7f45b!important}
[data-testid="stSidebar"] [data-testid="stPageLink"] a{border:1px solid #3c4667;border-radius:11px;padding:9px 12px;background:#202943}
.kicker{color:#ff5b35;font:500 10px 'DM Mono';letter-spacing:.16em;text-transform:uppercase}
.panel{padding:22px;border:1px solid #e5e0d6;border-radius:19px;background:#fffefa;margin:10px 0;box-shadow:0 8px 28px rgba(35,32,24,.045)}
.flow{display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;padding:20px;border:1px solid #e5e0d6;border-radius:16px;background:#fffefa}
.flow span{padding:10px 13px;border:1px solid #dedbd1;border-radius:9px;background:#f2f0e8;color:#323748;font-size:11px;font-weight:700}.flow b{color:#ff5b35}
a{color:#3e57f4}
div[data-testid="stSelectbox"]>div>div{background:#fffefa;color:#222638;border-color:#d9d4c8}
[data-testid="stButton"] button{background:#ff5b35;color:white;border:0;border-radius:10px;font-weight:800}
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}
h1{animation:rise .6s ease both}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="sidebar-brand"><div class="sidebar-monogram">MR<span>.</span></div><div class="sidebar-edition">PORTFOLIO / 2026</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-profile"><div class="sidebar-avatar">MR</div><div class="sidebar-name">Muhammad Rafique</div><div class="sidebar-role">A-Level Student · AI & Data Science<br>Python · Software Builder</div><div class="sidebar-status">BUILDING & LEARNING</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-section-label">QUICK LINKS</div><a class="sidebar-anchor" href="https://github.com/MuhammadRafiq215" target="_blank"><span class="nav-icon">⌘</span>GitHub profile ↗</a><a class="sidebar-anchor" href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank"><span class="nav-icon">in</span>LinkedIn profile ↗</a><a class="sidebar-anchor" href="mailto:muhammadrafiqcoder@gmail.com"><span class="nav-icon">✉</span>Send an email ↗</a>
    st.markdown('<hr><div class="sidebar-bottom-label">PORTFOLIO PAGES</div><div class="sidebar-bottom-note">Jump between the main sections of my work.</div>', unsafe_allow_html=True)
    st.page_link(ROOT / "main.py", label="⌂  Main")
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✳  Project Lab", disabled=True)
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘  GitHub Showcase")
 
st.markdown('<div class="kicker">Portfolio / Behind the builds</div>', unsafe_allow_html=True)
st.title("Project Lab")
st.write("A closer look at selected projects, their purpose, the tools involved and simplified system flows.")

items = {
    "EduBridge AI": {
        "kind": "AI · Education technology · Live",
        "summary": "An AI-powered education platform designed to support learners through subject-focused assistance, learning navigation and research-oriented tools.",
        "stack": "Python · Streamlit · Supabase · AI integrations · external data APIs",
        "flow": ["Learner", "Streamlit interface", "Learning tools", "AI / data services", "Useful guidance"],
        "url": "https://educationbridge-ai.streamlit.app/",
        "notes": ["Subject-focused learning assistance", "Learning navigation and research-oriented tools", "Designed around responsible and useful educational support"]
    },
    "Thor-Dataflow": {
        "kind": "Data workflows · Live",
        "summary": "A data workflow application for uploading datasets, performing analysis and presenting useful outputs.",
        "stack": "Python · data processing · analytics",
        "flow": ["Dataset upload", "Input checks", "Data processing", "Analysis", "Report / output"],
        "url": "https://muhammadrafique.pythonanywhere.com/",
        "notes": ["Dataset upload and analysis workflow", "Designed around practical data handling", "A live application is available at the linked deployment"]
    },
    "Student Management System": {
        "kind": "Application development · Live",
        "summary": "A student management solution intended to organise student information and support common academic administration workflows.",
        "stack": "Python · Flask · SQLAlchemy · Streamlit deployment",
        "flow": ["User", "Application interface", "Student records", "Database layer", "Management views"],
        "url": "https://student-manaagement-system.streamlit.app/",
        "notes": ["Student information management", "Python-based application development", "SQLAlchemy used in the project implementation"]
    },
    "FastAPI CSV Data Pipeline": {
        "kind": "Backend · Data processing",
        "summary": "A backend data-processing project tested with a dataset of 38,964 rows and 22 columns.",
        "stack": "Python · FastAPI · Pandas · REST API",
        "flow": ["CSV input", "API endpoint", "Validation", "Pandas processing", "Structured response"],
        "url": None,
        "notes": ["Demonstrates API-oriented data processing", "Test dataset size: 38,964 rows × 22 columns", "Explore the implementation through GitHub repositories"]
    },
    "Machine-learning experiments": {
        "kind": "Data science · Machine learning",
        "summary": "A collection of learning projects covering used-car analysis, employee attrition prediction, Iris classification and other structured-data exercises.",
        "stack": "Python · Pandas · NumPy · Scikit-learn",
        "flow": ["Dataset", "Cleaning", "Feature preparation", "Model training", "Evaluation"],
        "url": None,
        "notes": ["Used-car dataset analysis and model training", "Employee attrition prediction experiment", "Iris flower classification", "Car classification and Gold dataset analysis"]
    }
}

choice = st.selectbox("Choose a project", list(items.keys()))
item = items[choice]
st.markdown(f'<div class="kicker">{item["kind"]}</div>', unsafe_allow_html=True)
st.header(choice)
st.write(item["summary"])
st.markdown(f'<div class="panel"><b>Technology</b><p>{item["stack"]}</p></div>', unsafe_allow_html=True)
st.subheader("Simplified system flow")
flow = "".join(f'<span>{step}</span>' + ("<b>→</b>" if i < len(item["flow"]) - 1 else "") for i, step in enumerate(item["flow"]))
st.markdown(f'<div class="flow">{flow}</div>', unsafe_allow_html=True)
st.subheader("Project notes")
for note in item["notes"]:
    st.markdown(f"- {note}")
if item["url"]:
    st.link_button("Open live application", item["url"])
st.link_button("Explore GitHub repositories", "https://github.com/MuhammadRafiq215?tab=repositories")
st.caption("Architecture views are simplified explanatory diagrams. They do not imply unverified infrastructure, deployment details or performance claims.")
