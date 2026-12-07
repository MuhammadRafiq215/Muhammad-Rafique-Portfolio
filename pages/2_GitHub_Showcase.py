from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
st.set_page_config(page_title="GitHub Showcase | Muhammad Rafique", page_icon="⌘", layout="wide", initial_sidebar_state="expanded")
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
a{color:#3e57f4}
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
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✳  Project Lab")
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘  GitHub Showcase", disabled=True)
 
PROFILE = "https://github.com/MuhammadRafiq215"
REPOS = PROFILE + "?tab=repositories"
st.markdown('<div class="kicker">Portfolio / Open-source workspace</div>', unsafe_allow_html=True)
st.title("GitHub Showcase")
st.write("Explore the code behind the projects, browse repositories and follow ongoing development.")

left, right = st.columns([1.2, .8], gap="large")
with left:
    st.markdown('<div class="panel"><h3>MuhammadRafiq215</h3><p>Python · AI and data projects · application development · learning through building</p><p>Review source code, project documentation and commit history directly on GitHub.</p></div>', unsafe_allow_html=True)
    st.link_button("Open GitHub profile", PROFILE)
    st.link_button("Browse all repositories", REPOS)
with right:
    st.markdown('<div class="panel" style="border-top:5px solid #3e57f4"><div class="kicker">Professional network</div><h3>Connect beyond code</h3><p>Follow project updates, learning milestones and professional activity.</p></div>', unsafe_allow_html=True)
    st.link_button("Open LinkedIn profile", "https://www.linkedin.com/in/muhammad-rafique-ai")

st.subheader("Featured live builds")
cards = [
    ("EduBridge AI", "AI-powered education platform", "https://educationbridge-ai.streamlit.app/", "#ff5b35"),
    ("Thor-Dataflow", "Data workflow and analytics application", "https://muhammadrafique.pythonanywhere.com/", "#3e57f4"),
    ("Student Management System", "Student information management application", "https://student-manaagement-system.streamlit.app/", "#159b8d"),
]
cols = st.columns(3, gap="medium")
for col, (name, desc, url, accent) in zip(cols, cards):
    with col:
        st.markdown(f'<div class="panel" style="border-top:5px solid {accent}"><h3>{name}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
        st.link_button("Open live project", url)

st.subheader("Find work by topic")
topic = st.selectbox("Choose a GitHub search topic", ["AI and machine learning", "Data analysis and pipelines", "Python web applications", "All repositories"])
queries = {
    "AI and machine learning": "AI machine learning",
    "Data analysis and pipelines": "data analysis pipeline",
    "Python web applications": "Python Streamlit Flask",
    "All repositories": ""
}
query = queries[topic]
search_url = REPOS if not query else "https://github.com/MuhammadRafiq215?tab=repositories&q=" + query.replace(" ", "+")
st.link_button("Explore matching repositories on GitHub", search_url)
st.caption("Repository listings and live activity are opened directly on GitHub so the information remains current. This page does not invent contribution counts, stars or repository statistics.")
