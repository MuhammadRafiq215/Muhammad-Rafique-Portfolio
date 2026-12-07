from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent

st.set_page_config(page_title="GitHub Showcase | Muhammad Rafique", page_icon="⌘", layout="wide", initial_sidebar_state="expanded")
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
.panel{padding:22px;border:1px solid #dce3dc;border-radius:19px;background:#fffefa;height:100%;box-shadow:0 12px 35px rgba(25,45,35,.045)}
a{color:#b65e42}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div style="font:800 21px Manrope;color:#f3f6ef">MR<span style="color:#b6e36a">.</span></div><div style="font-size:9px;letter-spacing:.2em;color:#c5d5ce;margin:2px 0 18px">PORTFOLIO / NAVIGATION</div>', unsafe_allow_html=True)
    st.page_link(ROOT / "main.py", label="⌂ Portfolio Home")
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✦ Project Lab")
    st.page_link(Path(__file__).resolve(), label="⌘ GitHub Showcase")
    st.markdown("---")
    st.markdown('<a href="https://github.com/MuhammadRafiq215" target="_blank">GitHub ↗</a><br><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LinkedIn ↗</a>', unsafe_allow_html=True)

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
    st.markdown('<div class="panel"><div class="kicker">Professional network</div><h3>Connect beyond code</h3><p>Follow project updates, learning milestones and professional activity.</p></div>', unsafe_allow_html=True)
    st.link_button("Open LinkedIn profile", "https://www.linkedin.com/in/muhammad-rafique-ai")

st.subheader("Featured live builds")
cards = [
    ("EduBridge AI", "AI-powered education platform", "https://educationbridge-ai.streamlit.app/"),
    ("Thor-Dataflow", "Data workflow and analytics application", "https://muhammadrafique.pythonanywhere.com/"),
    ("Student Management System", "Student information management application", "https://student-manaagement-system.streamlit.app/")
]
cols = st.columns(3, gap="medium")
for col, (name, desc, url) in zip(cols, cards):
    with col:
        st.markdown(f'<div class="panel"><h3>{name}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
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
