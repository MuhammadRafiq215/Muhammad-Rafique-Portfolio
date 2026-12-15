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
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✳  Project Lab")
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘  GitHub Showcase", disabled=True)
    st.page_link(ROOT / "pages" / "3_AI_Data_Science_Gallery.py", label="✦  AI & Data Science Gallery")
    st.page_link(ROOT / "pages" / "4_Project_Stories.py", label="▣  Project Stories")
    st.markdown('<hr><div class="sidebar-section-label">CONNECT</div><div class="sidebar-socials"><a href="https://github.com/MuhammadRafiq215" target="_blank">GITHUB ↗</a><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LINKEDIN ↗</a><a href="mailto:muhammadrafiqcoder@gmail.com">EMAIL ↗</a></div>', unsafe_allow_html=True)
 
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
