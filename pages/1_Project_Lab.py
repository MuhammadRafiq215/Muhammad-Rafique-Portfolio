from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent

st.set_page_config(page_title="Project Lab | Muhammad Rafique", page_icon="✦", layout="wide", initial_sidebar_state="expanded")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
.stApp{background:radial-gradient(ellipse at 88% 4%,rgba(182,227,106,.22),transparent 27%),#f4f3ee;color:#14231f;font-family:'DM Sans',sans-serif}
.block-container{max-width:1100px;padding-top:1.5rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Manrope',sans-serif;color:#14231f}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#10231e,#18372e);border-right:1px solid rgba(255,255,255,.12)}
[data-testid="stSidebar"] a{color:#e3f0e8!important;text-decoration:none!important;font-weight:700}
p{color:#65736d;line-height:1.75}
.kicker{color:#087f68;font-size:10px;font-weight:800;letter-spacing:.2em;text-transform:uppercase}
.panel{padding:22px;border:1px solid #dce3dc;border-radius:19px;background:#fffefa;margin:10px 0;box-shadow:0 12px 35px rgba(25,45,35,.045)}
.flow{display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;padding:20px;border:1px solid #dce3dc;border-radius:16px;background:#fffefa}
.flow span{padding:10px 13px;border:1px solid #d7e5d9;border-radius:9px;background:#e9f2eb;color:#24483b;font-size:11px;font-weight:700}
.flow b{color:#b65e42}
a{color:#b65e42}
div[data-testid="stSelectbox"]>div>div{background:#fffefa;color:#14231f}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div style="font:800 21px Manrope;color:#f3f6ef">MR<span style="color:#b6e36a">.</span></div><div style="font-size:9px;letter-spacing:.2em;color:#c5d5ce;margin:2px 0 18px">PORTFOLIO / NAVIGATION</div>', unsafe_allow_html=True)
    st.page_link(ROOT / "main.py", label="⌂ Portfolio Home")
    st.page_link(Path(__file__).resolve(), label="✦ Project Lab")
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘ GitHub Showcase")
    st.markdown("---")
    st.markdown('<a href="https://github.com/MuhammadRafiq215" target="_blank">GitHub ↗</a><br><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LinkedIn ↗</a>', unsafe_allow_html=True)

GITHUB = "https://github.com/MuhammadRafiq215"
st.markdown('<div class="kicker">Portfolio / Deep dives</div>', unsafe_allow_html=True)
st.title("Project Lab")
st.write("A closer look at selected builds: the problem space, tools involved and simplified system flows. These portfolio summaries are designed to help visitors understand the work before exploring the code.")

items = {
    "EduBridge AI": {
        "kind": "AI · Education technology · Live",
        "summary": "An AI-supported learning platform designed to bring subject-focused help, learning navigation and research tools into one student-facing experience.",
        "stack": "Python · Streamlit · Supabase · AI services · external data APIs",
        "flow": ["Learner", "Streamlit interface", "Learning modules", "AI / data services", "Supabase"],
        "url": "https://educationbridge-ai.streamlit.app/",
        "notes": ["Student-facing education experience", "Subject and learning-oriented navigation", "Research-oriented tools and external data integration", "Supabase used for authentication and profile-related storage"]
    },
    "Thor-Dataflow": {
        "kind": "Data workflows · Live application",
        "summary": "A data workflow application centred on uploading structured files, analysing datasets and presenting useful outputs.",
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
st.link_button("Explore GitHub repositories", GITHUB + "?tab=repositories")
st.caption("Architecture views are simplified explanatory diagrams. They do not imply unverified infrastructure, deployment details or performance claims.")
