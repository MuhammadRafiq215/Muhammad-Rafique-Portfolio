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

/* Cleaner chrome, clearer type and richer interactions */
[data-testid="stSidebarNav"]{display:none!important}
div[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"],[data-testid="stHeaderActionElements"],.stAppDeployButton{display:none!important;visibility:hidden!important}
header[data-testid="stHeader"]{background:transparent!important}
h1,h2,h3,.section-title,.hero h1{text-wrap:balance}
h1,h2,h3{color:#151a2a!important}
p,.section-desc,.lead{color:#353c4c!important}
.kicker,.eyebrow,.section-kicker{color:#b8321c!important}
.panel h3,.project h3,.skill h3,.cert h3,.edu h3{color:#151a2a!important}
.panel p,.project p,.skill p,.cert p,.edu p{color:#3f4656!important}
.project,.skill,.cert,.edu,.panel{transition:transform .32s cubic-bezier(.2,.8,.2,1),box-shadow .32s,border-color .32s,filter .32s}
.project:hover,.panel:hover,.cert:hover,.edu:hover{transform:translateY(-6px);box-shadow:0 18px 38px rgba(30,38,68,.15);filter:saturate(1.06)}
.skill:hover{transform:translateY(-6px) scale(1.015)}
.btn,.navlinks a,.sidebar-anchor,.sidebar-socials a{transition:all .24s cubic-bezier(.2,.8,.2,1)}
.btn:hover{transform:translateY(-4px) scale(1.025)}
.sidebar-profile{animation:sidebarIn .7s cubic-bezier(.2,.8,.2,1) both}
.sidebar-anchor{animation:sidebarIn .55s both}
.hero .line-two{background:linear-gradient(95deg,#f34f2e 0%,#e34b72 45%,#6547dc 100%);-webkit-background-clip:text;background-clip:text;color:transparent!important;background-size:200% 200%;animation:gradientDrift 7s ease infinite}
.hero-label{border-color:#c9bba9!important;box-shadow:0 5px 18px rgba(35,38,60,.07)}
.project-icon{transition:transform .35s cubic-bezier(.2,.8,.2,1),filter .35s,box-shadow .35s}
.project:hover .project-icon{transform:translateY(-5px) rotate(3deg) scale(1.045);box-shadow:0 12px 24px rgba(30,38,68,.22)}
.project:hover .type{letter-spacing:.18em}
.project .type{transition:letter-spacing .3s}
.marquee-track{will-change:transform}
.hero-art{transition:transform .4s,box-shadow .4s}
.hero-art:hover{transform:translateY(-5px) rotate(.4deg);box-shadow:0 28px 55px rgba(43,37,26,.17)}
[data-testid="stButton"] button,[data-testid="stLinkButton"] a{transition:transform .2s,box-shadow .2s,filter .2s}
[data-testid="stButton"] button:hover,[data-testid="stLinkButton"] a:hover{transform:translateY(-2px);filter:saturate(1.12);box-shadow:0 8px 18px rgba(40,45,70,.15)}
@keyframes sidebarIn{from{opacity:0;transform:translateX(-12px)}to{opacity:1;transform:translateX(0)}}
@keyframes cardEnter{from{opacity:0;transform:translateY(18px) scale(.985)}to{opacity:1;transform:translateY(0) scale(1)}}
@keyframes gradientDrift{0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
@media(prefers-reduced-motion:no-preference){.project,.skill,.cert,.edu,.panel{animation:cardEnter .65s both}}
@media(max-width:760px){.block-container{padding-left:1rem!important;padding-right:1rem!important}.hero h1{letter-spacing:-.07em}.section-title{font-size:clamp(2rem,9vw,3rem)!important}p{line-height:1.72}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}


/* Shared editorial portfolio theme */
.stApp{background:linear-gradient(135deg,#f5eee5 0%,#f7e7dc 46%,#e8eaff 100%)!important;color:#171923!important}
.block-container{max-width:1320px;padding:1rem 2rem 4rem}
[data-testid="stSidebar"]{background:linear-gradient(160deg,#171d35,#25284b 62%,#402b50)!important;border-right:1px solid #4c5477!important}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#d2d8e8!important}
[data-testid="stSidebar"] a{color:#f9f5ed!important}
[data-testid="stSidebar"] a:hover{color:#d7ef65!important}
[data-testid="stSidebar"] [data-testid="stPageLink"] a{background:#2c3657!important;border:1px solid #596487!important;border-radius:11px;padding:10px 12px}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;color:#171923!important;letter-spacing:-.055em}
p{color:#454b5a!important;line-height:1.75}
.kicker,.section-kicker{color:#b33828!important}
.panel,.flow,.card{background:linear-gradient(145deg,#fff8eb,#ffe9df 58%,#eeeaff)!important;border:1px solid #dfd2c4!important;border-radius:19px!important;box-shadow:0 8px 25px #2e28300b}
[data-testid="stButton"] button,[data-testid="stLinkButton"] a{background:#f04e2e!important;color:white!important;border:0!important;border-radius:10px!important;font-weight:800!important}
[data-testid="stSelectbox"]>div>div,[data-testid="stTextInput"] input{background:#fff8ec!important;color:#22283a!important;border-color:#cfc0b1!important}
[data-testid="stSidebarNav"]{display:none!important}
@media(max-width:760px){.block-container{padding:1rem 1rem 3rem!important}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}}

</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="sidebar-brand"><div class="sidebar-monogram">MR<span>.</span></div><div class="sidebar-edition">PORTFOLIO / 2026</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-profile"><div class="sidebar-avatar">MR</div><div class="sidebar-name">Muhammad Rafique</div><div class="sidebar-role">A-Level Student · AI & Data Science<br>Python · Software Builder</div><div class="sidebar-status">BUILDING & LEARNING</div></div>', unsafe_allow_html=True)
    st.markdown('<hr><div class="sidebar-bottom-label">PORTFOLIO PAGES</div><div class="sidebar-bottom-note">Jump between the main sections of my work.</div>', unsafe_allow_html=True)
    st.page_link(ROOT / "main.py", label="⌂  Main")
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✳  Project Lab", disabled=True)
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘  GitHub Showcase")
    st.page_link(ROOT / "pages" / "3_AI_Data_Science_Gallery.py", label="✦  AI & Data Science Gallery")
    st.page_link(ROOT / "pages" / "4_Project_Stories.py", label="▣  Project Stories")
    st.markdown('<hr><div class="sidebar-section-label">CONNECT</div><div class="sidebar-socials"><a href="https://github.com/MuhammadRafiq215" target="_blank">GITHUB ↗</a><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LINKEDIN ↗</a><a href="mailto:muhammadrafiqcoder@gmail.com">EMAIL ↗</a></div>', unsafe_allow_html=True)
 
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
