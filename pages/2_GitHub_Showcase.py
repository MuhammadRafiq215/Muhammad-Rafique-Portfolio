from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent

st.set_page_config(page_title="GitHub Showcase | Muhammad Rafique", page_icon="⌘", layout="wide", initial_sidebar_state="expanded")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
.stApp{background:radial-gradient(ellipse at 82% 0%,rgba(100,71,218,.23),transparent 32%),radial-gradient(ellipse at 4% 35%,rgba(0,191,221,.12),transparent 27%),#070b18;color:#f3f6ff;font-family:'DM Sans',sans-serif}
.block-container{max-width:1180px;padding-top:1.5rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Manrope',sans-serif;color:#f3f6ff;letter-spacing:-.04em}
p{color:#aab6d0;line-height:1.78}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#080d1d,#10162b 55%,#17132e);border-right:1px solid rgba(130,163,240,.2)}
[data-testid="stSidebar"] a{color:#e6efff!important;text-decoration:none!important;font-weight:700}
[data-testid="stSidebar"] a:hover{color:#36e4f5!important}
[data-testid="stSidebar"] [data-testid="stPageLink"] a{border:1px solid rgba(117,160,241,.2);border-radius:11px;padding:9px 12px;background:rgba(255,255,255,.045)}
.kicker{color:#36e4f5;font-size:10px;font-weight:800;letter-spacing:.2em;text-transform:uppercase}
.panel{padding:22px;border:1px solid rgba(148,169,221,.2);border-radius:19px;background:linear-gradient(145deg,rgba(21,31,57,.96),rgba(12,19,38,.96));margin:10px 0;box-shadow:0 12px 35px rgba(0,0,0,.15)}
.flow{display:flex;gap:8px;align-items:center;justify-content:center;flex-wrap:wrap;padding:20px;border:1px solid rgba(148,169,221,.2);border-radius:16px;background:#0c1529}
.flow span{padding:10px 13px;border:1px solid rgba(54,228,245,.25);border-radius:9px;background:rgba(54,228,245,.1);color:#dcf8ff;font-size:11px;font-weight:700}.flow b{color:#ff70bd}
a{color:#ffc76a}
div[data-testid="stSelectbox"]>div>div{background:#111d36;color:#f3f6ff;border-color:rgba(120,170,245,.3)}
[data-testid="stButton"] button{background:linear-gradient(105deg,#08bfd5,#7165ff 58%,#d35cba);color:white;border:0;border-radius:11px;font-weight:800}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div style="font:800 21px Manrope;color:#f3f6ef">MR<span style="color:#b6e36a">.</span></div><div style="font-size:9px;letter-spacing:.2em;color:#c5d5ce;margin:2px 0 18px">PORTFOLIO / NAVIGATION</div>', unsafe_allow_html=True)
    st.page_link(ROOT / "main.py", label="⌂ Portfolio Home")
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✦ Project Lab")
    st.markdown("**⌘ GitHub Showcase**")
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
