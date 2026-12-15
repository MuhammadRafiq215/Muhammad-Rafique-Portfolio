from pathlib import Path
import base64
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Muhammad Rafique — AI, Data & Software",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).resolve().parent
GITHUB = "https://github.com/MuhammadRafiq215"
LINKEDIN = "https://www.linkedin.com/in/muhammad-rafique-ai"
EMAIL = "mailto:muhammadrafiqcoder@gmail.com"
LIVE = {
    "EduBridge AI": "https://educationbridge-ai.streamlit.app/",
    "Thor-Dataflow": "https://muhammadrafique.pythonanywhere.com/",
    "Student Management System": "https://student-manaagement-system.streamlit.app/",
}

CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root{--ink:#171923;--paper:#f5eee5;--orange:#f04e2e;--red:#b92e25;--blue:#304be8;--lime:#d7ef65;--violet:#7650d9;--muted:#525666}
.stApp{background:linear-gradient(135deg,#f5eee5 0%,#f7e7dc 46%,#e8eaff 100%);color:var(--ink);font-family:'DM Sans',sans-serif}
#MainMenu,footer,[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stStatusWidget"],[data-testid="stHeaderActionElements"],.stAppDeployButton{visibility:hidden;display:none}
header[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1320px;padding:1rem 2rem 4rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;color:var(--ink)!important;letter-spacing:-.055em}
p{color:#454b5a;line-height:1.75}
[data-testid="stSidebar"]{background:linear-gradient(160deg,#171d35,#25284b 62%,#402b50);border-right:1px solid #4c5477}
[data-testid="stSidebar"]>div{padding:1.1rem .9rem}
[data-testid="stSidebarNav"]{display:none}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#d2d8e8!important}
[data-testid="stSidebar"] a{color:#f9f5ed!important;text-decoration:none!important}
[data-testid="stSidebar"] a:hover{color:var(--lime)!important}
[data-testid="stSidebar"] [data-testid="stPageLink"] a{background:#2c3657;border:1px solid #596487;border-radius:11px;padding:10px 12px;font-weight:700}
.sidebar-top{display:flex;justify-content:space-between;align-items:center;margin:5px 2px 18px}
.sidebar-logo{font:700 26px 'Space Grotesk';color:white;letter-spacing:-.09em}.sidebar-logo span{color:#ff7957}
.sidebar-edition{font:9px 'DM Mono';color:#bac5e0;letter-spacing:.13em}
.profile-card{padding:16px;border-radius:17px;background:linear-gradient(145deg,#39496f,#2b3155 65%,#49315e);border:1px solid #637196;margin-bottom:18px;box-shadow:0 14px 30px #090e243d}
.profile-monogram{width:46px;height:46px;display:grid;place-items:center;border-radius:14px;background:linear-gradient(135deg,#ff714d,#ffc66b 55%,#d7ef65);font:700 18px 'Space Grotesk';color:#1e2941}
.profile-name{font:700 15px 'Space Grotesk';color:white;margin-top:12px}
.profile-role{font-size:10px;color:#d4dced;margin-top:4px;line-height:1.6}
.status{display:inline-flex;gap:7px;align-items:center;margin-top:13px;padding:6px 9px;border-radius:99px;background:#203d3d;color:#b9f2d4;font:9px 'DM Mono';letter-spacing:.08em}
.status:before{content:'';width:6px;height:6px;border-radius:50%;background:#64e0a1;box-shadow:0 0 0 4px #64e0a126}
.side-label{font:9px 'DM Mono';color:#aebcda;letter-spacing:.16em;margin:18px 4px 9px}
.side-social{display:flex;gap:6px;flex-wrap:wrap}.side-social a{font:9px 'DM Mono';padding:8px 9px;background:#2b3657;border:1px solid #586589;border-radius:9px}
.topbar{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:13px 17px;border:1px solid #e0d2c5;border-radius:15px;background:#fff9efdb;box-shadow:0 8px 25px #34281b0c}
.brand{font:700 14px 'Space Grotesk';color:#1b1d28}.brand b{color:var(--orange)}
.nav{display:flex;gap:17px;flex-wrap:wrap}.nav a{font:700 9px 'DM Mono';letter-spacing:.1em;color:#4e5262;text-decoration:none}.nav a:hover{color:var(--orange)}
.hero{padding:46px 0 32px;animation:enter .8s cubic-bezier(.2,.8,.2,1) both}
.eyebrow{font:500 10px 'DM Mono';letter-spacing:.16em;text-transform:uppercase;color:#8e3028}
.availability{display:inline-flex;align-items:center;gap:9px;padding:9px 12px;border:1px solid #d7c7b8;border-radius:99px;background:#fff8eb;font:10px 'DM Mono';color:#343849}
.dot{width:7px;height:7px;border-radius:50%;background:#3ab883;box-shadow:0 0 0 4px #3ab88322}
.hero h1{font-size:clamp(3.5rem,7vw,6.9rem);line-height:.9;letter-spacing:-.085em;margin:22px 0}
.hero h1 .hot{background:linear-gradient(100deg,#e94227,#e54f65 55%,#7050d9);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero-copy{font-size:15px;max-width:650px;line-height:1.9;color:#3e4554}
.case-study{padding:26px;border-radius:22px;background:linear-gradient(135deg,#171d35,#2c3157 68%,#46335e);border:1px solid #626b91;color:#fff;box-shadow:0 18px 42px #1c23451c}
.case-study h3{color:#fff!important;font-size:clamp(1.5rem,3vw,2.2rem);margin:8px 0}
.case-study p{color:#d8deee!important;font-size:12px}
.case-label{font:700 9px 'DM Mono';letter-spacing:.16em;color:#d7ef65}
.case-chip{display:inline-block;padding:7px 10px;margin:5px 5px 0 0;border:1px solid #7a83a7;border-radius:99px;background:#ffffff0d;color:#f4f4fa;font:9px 'DM Mono'}
.case-note{padding:14px 16px;border-radius:13px;background:#ffffff0c;border:1px solid #ffffff20;color:#e1e5f1;font-size:11px;line-height:1.7}

.chips{display:flex;gap:7px;flex-wrap:wrap;margin:18px 0 22px}.chip{font:700 9px 'DM Mono';padding:8px 10px;border-radius:99px;background:#fff8eb;border:1px solid #d9cabb;color:#33394a}
.action{display:inline-block;padding:12px 16px;margin:4px 7px 4px 0;border-radius:10px;text-decoration:none!important;font-size:11px;font-weight:800;background:#fff8eb;color:#252a3b!important;border:1px solid #d7c8b9;transition:.22s}
.action.primary{background:linear-gradient(100deg,#f04e2e,#e86b42);color:white!important;border-color:#e94d30;box-shadow:0 6px 0 #b93725}
.action:hover{transform:translateY(-3px);box-shadow:0 12px 22px #252a3b20}
.visual{position:relative;overflow:hidden;border-radius:25px;border:1px solid #d9cabc;background:#c83c2b;box-shadow:0 22px 50px #2d263b26;min-height:390px}
.visual img{display:block;width:100%;height:100%;min-height:390px;object-fit:cover}
.visual-tag{position:absolute;padding:10px 13px;border-radius:10px;font:700 9px 'DM Mono';box-shadow:0 8px 18px #1113;animation:float 5s ease-in-out infinite}
.visual-tag.a{left:5%;top:8%;background:#d7ef65;color:#1e2433;transform:rotate(-5deg)}
.visual-tag.b{right:5%;bottom:8%;background:#304be8;color:white;animation-delay:-2s}
.marquee{overflow:hidden;margin:16px 0 8px;padding:13px 0;background:linear-gradient(90deg,#d7ef65,#ffbd8b 45%,#b7c1ff);border-block:1px solid #d5c7b8}
.marquee-track{display:flex;gap:36px;width:max-content;white-space:nowrap;animation:marquee 26s linear infinite}
.marquee span{font:700 10px 'DM Mono';letter-spacing:.14em;color:#202638}.marquee i{font-style:normal;color:#d94b2d;padding-left:34px}
.section{padding:50px 0 12px;scroll-margin-top:18px}
.kicker{font:500 10px 'DM Mono';letter-spacing:.16em;text-transform:uppercase;color:#b33828}
.section-title{font:700 clamp(2.3rem,4.8vw,4rem)/1 'Space Grotesk';letter-spacing:-.07em;margin:11px 0;color:#171923}
.section-copy{max-width:760px;color:#4b5060;font-size:13px;margin-bottom:23px}
.card{height:100%;padding:23px;border:1px solid #dfd2c4;border-radius:19px;background:linear-gradient(145deg,#fff8eb,#ffe9df 58%,#eeeaff);box-shadow:0 8px 25px #2e28300b;transition:transform .25s,box-shadow .25s}
.card:hover{transform:translateY(-5px);box-shadow:0 17px 34px #2e283022}
.card h3{font-size:18px;margin:0 0 10px}.card p{font-size:12px;margin:0;color:#414859}
.card.blue{background:linear-gradient(145deg,#e8efff,#eae4ff 70%,#fae6ef)}
.card.green{background:linear-gradient(145deg,#f0f6d9,#ddf2e9)}
.card.dark{background:linear-gradient(125deg,#1d2949,#3c2d5d);border-color:#596487;color:white}.card.dark h3{color:white!important}.card.dark p{color:#d6dced}
.project{min-height:315px;display:flex;flex-direction:column;gap:10px;position:relative;overflow:hidden}
.project:after{content:'';position:absolute;width:125px;height:125px;right:-60px;top:-60px;border-radius:50%;background:var(--accent);opacity:.16;transition:transform .3s}
.project:hover:after{transform:scale(1.7)}
.project-cover{display:block;width:100%;height:150px;object-fit:cover;border-radius:14px;border:1px solid #ffffff55;box-shadow:0 10px 24px #17192320}
.project-kind{font:700 9px 'DM Mono';letter-spacing:.12em;text-transform:uppercase;color:var(--accent)}
.project h3{font-size:17px;margin:0}.project p{font-size:11px;line-height:1.7}
.tags{display:flex;gap:6px;flex-wrap:wrap}.tag{font:700 8px 'DM Mono';padding:5px 7px;border:1px solid #d7ccbe;border-radius:99px;background:#fff9ed;color:#343b4c}
.project a{margin-top:auto;color:var(--accent);font-size:10px;font-weight:800;text-decoration:none}
.metric-label{font:9px 'DM Mono';letter-spacing:.12em;color:#646a78;text-transform:uppercase}
.metric-value{font:700 29px 'Space Grotesk';color:#1b2030;margin-top:4px}
.skill{padding:18px;border-radius:15px;border:1px solid #dfd2c4;background:linear-gradient(145deg,#fff7e9,#e7edff);border-top:4px solid var(--accent);min-height:115px}
.skill h3{font-size:14px;margin:0 0 7px}.skill p{font-size:10px;line-height:1.65}
.timeline{border-left:2px solid #d8cabb;padding-left:19px;margin:8px 0 0 4px}
.event{position:relative;padding:0 0 21px}.event:before{content:'';position:absolute;left:-25px;top:4px;width:10px;height:10px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px #f5eee5}
.event strong{display:block;font-size:13px;color:#202638}.event span{font:9px 'DM Mono';color:#777b88}.event p{font-size:11px;margin:5px 0 0}
.contact{padding:35px;border-radius:23px;background:linear-gradient(115deg,#1d2949,#3b2c61 60%,#244e59);color:white;position:relative;overflow:hidden}
.contact:after{content:'✳';position:absolute;right:4%;top:-50px;font-size:190px;color:#d7ef651c;animation:spin 24s linear infinite}
.contact h2{font:700 clamp(2.1rem,4vw,3.4rem) 'Space Grotesk';color:white!important;letter-spacing:-.07em}
.contact p{color:#d5dced;max-width:650px;font-size:13px}
.footer{border-top:1px solid #d9cbbb;margin-top:50px;padding-top:18px;text-align:center;font:9px 'DM Mono';letter-spacing:.08em;color:#747987}
div[data-testid="stSelectbox"] label,div[data-testid="stTextInput"] label{font-size:10px;font-weight:800;color:#3d4555}
div[data-testid="stSelectbox"]>div>div,div[data-testid="stTextInput"] input{background:#fff8ec;color:#22283a;border-color:#cfc0b1}
div[data-testid="stTabs"] button{font-weight:800;color:#43495a}
div[data-testid="stTabs"] button[aria-selected="true"]{color:#e64c2d}
[data-testid="stButton"] button,[data-testid="stLinkButton"] a{background:#f04e2e;color:white;border:0;border-radius:10px;font-weight:800}
@keyframes enter{from{opacity:0;transform:translateY(25px)}to{opacity:1;transform:translateY(0)}}
@keyframes float{0%,100%{translate:0 0}50%{translate:0 -9px}}
@keyframes marquee{to{transform:translateX(-50%)}}
@keyframes spin{to{transform:rotate(360deg)}}
@media(max-width:760px){.block-container{padding:1rem 1rem 3rem}.nav{display:none}.hero{padding:28px 0}.hero h1{font-size:3.5rem}.visual,.visual img{min-height:260px}.section{padding-top:38px}.card{padding:18px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="sidebar-top"><div class="sidebar-logo">MR<span>.</span></div><div class="sidebar-edition">PORTFOLIO / DEC 2026</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="profile-card"><div class="profile-monogram">MR</div><div class="profile-name">Muhammad Rafique</div><div class="profile-role">A-Level Student · AI & Data Science<br>Python · Software Builder</div><div class="status">BUILDING & LEARNING</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="side-label">PORTFOLIO PAGES</div>', unsafe_allow_html=True)
    st.page_link(ROOT / "main.py", label="⌂  Main portfolio")
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✳  Project Lab")
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘  GitHub Showcase")
    st.page_link(ROOT / "pages" / "3_AI_Data_Science_Gallery.py", label="✦  AI & Data Science Gallery")
    st.page_link(ROOT / "pages" / "4_Project_Stories.py", label="▣  Project Stories")
    st.markdown('<div class="side-label">CONNECT</div><div class="side-social"><a href="https://github.com/MuhammadRafiq215" target="_blank">GITHUB ↗</a><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LINKEDIN ↗</a><a href="mailto:muhammadrafiqcoder@gmail.com">EMAIL ↗</a></div>', unsafe_allow_html=True)

def section(number, title, copy):
    st.markdown(f'<div class="section"><div class="kicker">{number}</div><div class="section-title">{title}</div><div class="section-copy">{copy}</div></div>', unsafe_allow_html=True)

def project_card(item, index):
    title, kind, desc, tech, url, mark = item
    colours = ["#ed4d2e","#304be8","#7950d8","#138f83","#b77b16","#d34f83"]
    accent = colours[index % len(colours)]
    tags = "".join(f'<span class="tag">{t}</span>' for t in tech)
    href = url or f"{GITHUB}?tab=repositories"
    label = "OPEN LIVE PROJECT ↗" if url else "EXPLORE REPOSITORIES ↗"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 360"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{accent}"/><stop offset="1" stop-color="#171d35"/></linearGradient></defs><rect width="900" height="360" rx="28" fill="url(#g)"/><g opacity=".18" stroke="#fff"><path d="M0 90H900M0 180H900M0 270H900M150 0V360M300 0V360M450 0V360M600 0V360M750 0V360"/></g><circle cx="720" cy="90" r="135" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2"/><circle cx="720" cy="90" r="95" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="2"/><rect x="72" y="70" width="250" height="220" rx="22" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".35"/><text x="104" y="205" fill="#fff" font-family="Arial" font-size="72" font-weight="700">{mark}</text><text x="365" y="175" fill="#fff" font-family="Arial" font-size="25" font-weight="700" letter-spacing="5">PROJECT / {index+1:02d}</text><path d="M365 205H760" stroke="#fff" stroke-opacity=".6" stroke-width="3"/><text x="365" y="245" fill="#fff" fill-opacity=".8" font-family="Arial" font-size="18">CONCEPT VISUAL · PORTFOLIO</text></svg>"""
    art = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    st.markdown(f'<div class="card project" style="--accent:{accent}"><img class="project-cover" src="data:image/svg+xml;base64,{art}" alt="{title} conceptual project artwork"><div class="project-kind">{kind}</div><h3>{title}</h3><p>{desc}</p><div class="tags">{tags}</div><a href="{href}" target="_blank" rel="noopener">{label}</a></div>', unsafe_allow_html=True)

st.markdown('<div id="top"></div><div class="topbar"><div class="brand">MR<b>.</b> &nbsp; MUHAMMAD RAFIQUE</div><div class="nav"><a href="#about">ABOUT</a><a href="#work">WORK</a><a href="#case-studies">CASE STUDIES</a><a href="#skills">SKILLS</a><a href="#journey">JOURNEY</a><a href="#contact">CONTACT</a></div></div>', unsafe_allow_html=True)

left, right = st.columns([1.13,.87], gap="large", vertical_alignment="center")
with left:
    st.markdown('<div class="hero"><div class="availability"><span class="dot"></span> A-LEVEL STUDENT · AI & DATA SCIENCE · SOFTWARE</div><h1>Curious mind.<br><span class="hot">Bold ideas.</span><br>Useful builds.</h1><div class="hero-copy">I’m Muhammad Rafique — an A-Level student exploring Artificial Intelligence, Data Science and software engineering. I learn by building practical applications, experimenting with data and turning ideas into useful digital experiences.</div><div class="chips"><span class="chip">PYTHON</span><span class="chip">ARTIFICIAL INTELLIGENCE</span><span class="chip">DATA SCIENCE</span><span class="chip">SOFTWARE</span><span class="chip">MATHEMATICS · PHYSICS · CS</span></div><a class="action primary" href="#work">EXPLORE MY WORK ↗</a><a class="action" href="https://github.com/MuhammadRafiq215" target="_blank">GITHUB ↗</a><a class="action" href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LINKEDIN ↗</a></div>', unsafe_allow_html=True)
with right:
    art = ROOT / "assets" / "hero.svg"
    if art.exists():
        encoded = base64.b64encode(art.read_bytes()).decode("utf-8")
        st.markdown(f'<div class="visual"><div class="visual-tag a">IDEAS → IMPACT</div><div class="visual-tag b">AI / DATA / CODE</div><img src="data:image/svg+xml;base64,{encoded}" alt="Illustrated creative technology workspace"></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="visual" style="display:grid;place-items:center;color:white;font:700 90px Space Grotesk">MR.</div>', unsafe_allow_html=True)

st.markdown('<div class="marquee"><div class="marquee-track"><span>BUILD WITH CURIOSITY <i>✳</i></span><span>THINK IN SYSTEMS <i>✳</i></span><span>MAKE DATA USEFUL <i>✳</i></span><span>DESIGN WITH INTENTION <i>✳</i></span><span>BUILD WITH CURIOSITY <i>✳</i></span><span>THINK IN SYSTEMS <i>✳</i></span><span>MAKE DATA USEFUL <i>✳</i></span><span>DESIGN WITH INTENTION <i>✳</i></span></div></div>', unsafe_allow_html=True)

metrics = st.columns(4, gap="medium")
for col, value, label in zip(metrics, ["8","3","38,964","3"], ["SELECTED PROJECTS","LIVE APPLICATIONS","ROWS IN A PIPELINE TEST","A-LEVEL SUBJECTS"]):
    with col:
        st.markdown(f'<div class="card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>', unsafe_allow_html=True)

st.markdown('<div id="about"></div>', unsafe_allow_html=True)
section("01 / THE PERSON", "Curiosity, meet execution.", "A growing technical foundation shaped by formal study, independent learning and hands-on building.")
a,b = st.columns([1.1,.9],gap="large")
with a:
    st.markdown('<div class="card"><h3>Who I am</h3><p>I am an A-Level student with a strong interest in Artificial Intelligence, Data Science and software engineering. My learning combines academic study, independent exploration and practical Python projects across data analysis, machine learning and application development.</p><br><p>I enjoy understanding how systems work, experimenting with ideas and improving a project through iteration. My long-term direction is to study computing and AI, strengthen my foundations and contribute to useful, responsible technology.</p></div>',unsafe_allow_html=True)
with b:
    st.markdown('<div class="card blue"><h3>My working principles</h3><p><b>01 · LEARN</b><br>Build strong foundations in mathematics, computing and AI.</p><br><p><b>02 · BUILD</b><br>Turn concepts into working applications and data-driven tools.</p><br><p><b>03 · IMPROVE</b><br>Test, reflect, refine and keep learning from each iteration.</p></div>',unsafe_allow_html=True)

st.markdown('<div id="work"></div>',unsafe_allow_html=True)
section("02 / SELECTED WORK","Projects with a purpose.","A selection of live applications, data workflows and machine-learning experiments. Use the filters to find a project that interests you.")
projects = [
    ("EduBridge AI","AI · EDTECH · LIVE","An education-focused research and learning prototype with subject workspaces, curated learning resources and transparent educational data-science experiments.",["Python","Streamlit","Supabase","AI"],LIVE["EduBridge AI"],"EDU"),
    ("Thor-Dataflow","DATA WORKFLOWS · LIVE","A data workflow application for uploading datasets, performing analysis and presenting useful outputs.",["Python","Data processing","Analytics"],LIVE["Thor-Dataflow"],"DATA"),
    ("Student Management System","APPLICATION · LIVE","A student management application designed to organise student information and support academic administration workflows.",["Python","Flask","SQLAlchemy"],LIVE["Student Management System"],"SMS"),
    ("FastAPI CSV Data Pipeline","BACKEND · DATA","An API-based CSV processing project tested with a dataset containing 38,964 rows and 22 columns.",["Python","FastAPI","Pandas","REST API"],None,"API"),
    ("Used-Car Analysis & Model Training","DATA SCIENCE · ML","A project exploring used-car data, feature preparation and model training to investigate patterns in vehicle pricing.",["Python","Pandas","NumPy","Scikit-learn"],None,"ML"),
    ("Employee Attrition Predictor","MACHINE LEARNING","A predictive modelling project exploring employee data and factors associated with attrition.",["Python","Pandas","Scikit-learn"],None,"AI"),
    ("Iris Flower Classification","ML · CLASSIFICATION","A foundational classification project exploring supervised learning with flower measurements.",["Python","Pandas","Scikit-learn"],None,"IRIS"),
    ("Car Classification & Gold Dataset Analysis","DATA ANALYSIS · ML","Learning projects exploring structured datasets, classification workflows and practical analysis techniques.",["Python","Pandas","Visualization"],None,"DS"),
]
f1,f2 = st.columns([.8,1.2],gap="medium")
with f1:
    category = st.selectbox("FILTER PROJECTS",["All projects","Live applications","AI & machine learning","Data & backend"])
with f2:
    query = st.text_input("SEARCH THE PROJECT LIBRARY",placeholder="Try Python, AI, API, education...")
filtered = projects
if category == "Live applications":
    filtered = [p for p in filtered if p[4]]
elif category == "AI & machine learning":
    filtered = [p for p in filtered if any(t in p[1].lower() for t in ["ai","machine","ml","classification"])]
elif category == "Data & backend":
    filtered = [p for p in filtered if any(t in p[1].lower() for t in ["data","backend"])]
if query.strip():
    q = query.strip().lower()
    filtered = [p for p in filtered if q in " ".join([p[0],p[1],p[2]," ".join(p[3])]).lower()]
st.caption(f"Showing {len(filtered)} of {len(projects)} selected projects")
for i in range(0,len(filtered),2):
    c1,c2 = st.columns(2,gap="large")
    for col,item in zip((c1,c2),filtered[i:i+2]):
        with col:
            project_card(item,projects.index(item))


st.markdown('<div id="case-studies"></div>',unsafe_allow_html=True)
section("03 / PROJECT CASE STUDIES","Go beyond the project card.","Choose a flagship build to explore its purpose, product focus and technical direction. Descriptions stay grounded in the work rather than invented performance claims.")
case_studies = {
    "EduBridge AI": {
        "label":"AI × EDUCATION",
        "headline":"Make learning feel more connected.",
        "summary":"An education-focused research and learning prototype combining subject workspaces, curated learning resources and documented machine-learning research.",
        "focus":"Combining student-facing subject workspaces, a curated offline knowledge library and transparent public-dataset research.",
        "stack":["Python","Streamlit","Supabase","scikit-learn"],
        "live":LIVE["EduBridge AI"],
        "repo":"https://github.com/MuhammadRafiq215/EduBridge-AI",
        "accent":"#ff7657"
    },
    "Thor-Dataflow": {
        "label":"DATA × WORKFLOWS",
        "headline":"Give datasets a useful next step.",
        "summary":"A data workflow application focused on bringing dataset upload, analysis and reporting into one practical experience.",
        "focus":"A user-oriented flow from bringing in a CSV dataset to exploring its contents and useful analytical outputs.",
        "stack":["Python","CSV workflows","Data analysis","Reporting"],
        "live":LIVE["Thor-Dataflow"],
        "repo":"https://github.com/MuhammadRafiq215/Thor-Dataflow",
        "accent":"#7b91ff"
    },
    "Northstar Student Management": {
        "label":"EDTECH × APPLICATION ENGINEERING",
        "headline":"Bring school information into one workflow.",
        "summary":"A student management application intended to support student information and everyday academic administration.",
        "focus":"Structuring school-related records and administrative tasks through a dedicated application interface.",
        "stack":["Python","Flask","SQLAlchemy","Application workflows"],
        "live":LIVE["Student Management System"],
        "repo":"https://github.com/MuhammadRafiq215?tab=repositories",
        "accent":"#39bca7"
    }
}
case_name = st.selectbox("EXPLORE A FLAGSHIP PROJECT",list(case_studies.keys()),key="case_study_explorer")
case = case_studies[case_name]
case_tags = "".join(f'<span class="case-chip">{tag}</span>' for tag in case["stack"])
case_html = f"""
<div class="case-study" style="border-top:4px solid {case["accent"]}">
  <div class="case-label">{case["label"]} &nbsp; / &nbsp; FEATURED CASE STUDY</div>
  <h3>{case_name}</h3>
  <div style="font:700 clamp(1.1rem,2.5vw,1.6rem) 'Space Grotesk';color:#fff;margin:8px 0 12px">{case["headline"]}</div>
  <p>{case["summary"]}</p>
  <div class="case-note"><b style="color:#d7ef65">PRODUCT FOCUS</b><br>{case["focus"]}</div>
  <div style="margin-top:16px;font:700 9px 'DM Mono';letter-spacing:.14em;color:#c3cbe0">TECHNOLOGY & CONCEPTS</div>
  <div>{case_tags}</div>
</div>
"""
st.markdown(case_html,unsafe_allow_html=True)
case_left,case_right=st.columns(2,gap="medium")
with case_left:
    st.link_button("OPEN LIVE APPLICATION ↗",case["live"],use_container_width=True)
with case_right:
    st.link_button("VIEW SOURCE / GITHUB REPOSITORIES ↗",case["repo"],use_container_width=True)

section("04 / INTERACTIVE SHOWCASE","Explore the work, not just the screenshots.","Open a live application inside this page where embedding is supported, or launch it in a separate tab for the full experience.")
tab1,tab2 = st.tabs(["✳  LIVE PRODUCT PREVIEW","▣  PROJECT WALKTHROUGH"])
with tab1:
    selected = st.selectbox("CHOOSE A LIVE BUILD",list(LIVE.keys()),key="preview_project")
    st.markdown(f'<div class="card blue"><h3>{selected}</h3><p>This is a live application preview. You can interact with the embedded app if the hosting site permits framing. For the complete experience, open the application in a new tab.</p><a href="{LIVE[selected]}" target="_blank">OPEN FULL APPLICATION ↗</a></div>',unsafe_allow_html=True)
    st.markdown('<div class="card"><h3>Preview note</h3><p>Some hosting providers block their applications from being displayed inside another website. Use the direct launch link below for a reliable preview.</p></div>',unsafe_allow_html=True)
    st.link_button("OPEN FULL APPLICATION ↗", LIVE[selected], use_container_width=True)
with tab2:
    st.markdown('<div class="card dark"><div class="kicker" style="color:#d7ef65">RAF I Q U E E / MOTION STUDIES · 15 DEC 2026</div><h3>Projects, in motion.</h3><p>An original animated preview layer for selected builds. These are conceptual motion graphics, not fabricated screen recordings. Explore the live applications in the preview tab.</p></div>',unsafe_allow_html=True)
    reel_projects = {
        "FastAPI CSV Data Pipeline": ("DATA × API", "A structured route for tabular data.", "An API-based CSV processing project tested with a dataset containing 38,964 rows and 22 columns.", "#31bca8", "#5278ff", GITHUB+"?tab=repositories", "data"),
        "Used-Car Analysis & Model Training": ("MACHINE LEARNING", "Explore features. Train. Review.", "A project exploring used-car data, feature preparation and model training.", "#e2a84d", "#7650d9", GITHUB+"?tab=repositories", "data"),
        "Employee Attrition Predictor": ("MACHINE LEARNING", "Find patterns in structured data.", "A predictive modelling project exploring employee data and factors associated with attrition.", "#db719b", "#7650d9", GITHUB+"?tab=repositories", "data"),
        "Iris Flower Classification": ("CLASSIFICATION", "A foundational supervised-learning study.", "A classification project using flower measurements.", "#b28aff", "#5278ff", GITHUB+"?tab=repositories", "data"),
        "Car Classification & Gold Dataset Analysis": ("DATA SCIENCE", "Turn structured data into findings.", "Learning projects exploring structured datasets, classification and practical analysis.", "#d88b55", "#31bca8", GITHUB+"?tab=repositories", "data"),
        "EduBridge AI": ("AI × EDUCATION", "A smarter space to learn.", "An AI-powered education platform built around subject-focused learning assistance and educational tools.", "#ff6748", "#8b72ff", LIVE["EduBridge AI"], "learning"),
        "Thor-Dataflow": ("DATA × WORKFLOWS", "From raw data to insight.", "A data workflow application for uploading datasets, performing analysis and presenting useful outputs.", "#5278ff", "#27c9b2", LIVE["Thor-Dataflow"], "data"),
        "Student Management System": ("SCHOOL × MANAGEMENT", "Bringing school workflows together.", "A student management application designed to organise student information and support academic administration workflows.", "#22a994", "#6682ff", LIVE["Student Management System"], "school"),
    }
    spotlight_name = st.selectbox("CHOOSE A CINEMATIC SPOTLIGHT", list(reel_projects), key="cinematic_spotlight")
    eyebrow, tagline, copy, accent, accent2, project_url, kind = reel_projects[spotlight_name]
    if kind == "learning":
        visual = '<div class="tiles"><span>MATH</span><span>PHYSICS</span><span>CHEM</span><span>CS</span></div>'
    elif kind == "school":
        visual = '<div class="people"><i></i><i></i><i></i><i></i></div><div class="lines"><i></i><i></i><i></i></div>'
    else:
        visual = '<div class="bars"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>'
    reel_html = f"""
    <html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>
    *{{box-sizing:border-box}}body{{margin:0;background:transparent;font-family:Arial,sans-serif;color:#fff}}
    .stage{{position:relative;overflow:hidden;min-height:385px;padding:30px;border-radius:23px;background:radial-gradient(circle at 85% 15%,{accent}66,transparent 34%),linear-gradient(135deg,#11172d,#29294e 65%,#171d35);border:1px solid #ffffff22}}
    .stage:before{{content:"";position:absolute;inset:0;background-image:linear-gradient(#ffffff0b 1px,transparent 1px),linear-gradient(90deg,#ffffff0b 1px,transparent 1px);background-size:36px 36px}}
    .orbit{{position:absolute;width:235px;height:235px;right:5%;top:-45px;border:1px solid {accent}88;border-radius:50%;animation:spin 20s linear infinite}}.orbit:before,.orbit:after{{content:"";position:absolute;inset:25px;border:1px solid #ffffff25;border-radius:50%}}.orbit:after{{inset:60px}}
    .top,.body,.mock,.chips{{position:relative;z-index:1}}.top{{display:flex;justify-content:space-between;font:700 10px monospace;letter-spacing:1.5px;color:#c7cde0}}
    .eyebrow{{margin-top:38px;color:{accent};font:700 11px monospace;letter-spacing:2px}}h1{{font-size:clamp(32px,6vw,55px);line-height:1.05;letter-spacing:-2px;margin:12px 0;color:#fff}}.tag{{font-size:18px;color:#d8dced;margin:0 0 22px}}
    .mock{{height:145px;padding:12px;border-radius:17px;background:#f5f1e9;box-shadow:0 18px 55px #0005;animation:lift 5s ease-in-out infinite}}.screen{{height:100%;padding:18px;border-radius:11px;background:#1c2745;overflow:hidden}}.label{{font:700 10px monospace;color:#b9c6df;letter-spacing:1px}}
    .tiles{{display:flex;gap:9px;margin-top:18px}}.tiles span{{flex:1;padding:18px 4px;text-align:center;border-radius:9px;background:{accent}bb;font:700 10px monospace;animation:pulse 3s ease-in-out infinite}}.tiles span:nth-child(even){{animation-delay:.5s}}
    .bars{{display:flex;align-items:end;gap:12px;height:82px;margin-top:12px}}.bars i{{width:8%;height:var(--h);border-radius:7px 7px 2px 2px;background:{accent};animation:grow 2.4s ease-in-out infinite alternate}}.bars i:nth-child(1){{--h:35%}}.bars i:nth-child(2){{--h:68%;animation-delay:.2s}}.bars i:nth-child(3){{--h:48%;animation-delay:.4s}}.bars i:nth-child(4){{--h:86%;animation-delay:.6s}}.bars i:nth-child(5){{--h:60%;animation-delay:.8s}}.bars i:nth-child(6){{--h:95%;animation-delay:1s}}.bars i:nth-child(7){{--h:72%;animation-delay:1.2s}}.bars i:nth-child(8){{--h:88%;animation-delay:1.4s}}
    .people{{display:flex;gap:14px;margin-top:14px}}.people i{{width:18%;height:62px;border-radius:10px;background:linear-gradient(180deg,{accent},#ffffff22);border:1px solid #ffffff35;animation:pulse 3s infinite}}.lines{{display:flex;gap:10px;margin-top:10px}}.lines i{{width:18%;height:5px;background:#dbe2f1;border-radius:8px;opacity:.65}}
    .chips{{display:flex;gap:9px;flex-wrap:wrap;margin-top:18px}}.chips span{{padding:7px 11px;border:1px solid {accent}aa;border-radius:30px;background:#ffffff0b;font:700 9px monospace;color:#f3f4f8}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}@keyframes lift{{50%{{transform:translateY(-5px)}}}}@keyframes pulse{{50%{{filter:brightness(1.5);transform:translateY(-3px)}}}}@keyframes grow{{to{{transform:scaleY(.65);transform-origin:bottom}}}}
    @media(prefers-reduced-motion:reduce){{*,*:before,*:after{{animation:none!important}}}}
    </style></head><body><div class="stage"><div class="orbit"></div><div class="top"><span>MR. / MUHAMMAD RAFIQUE</span><span>SELECTED WORK · 2026</span></div><div class="body"><div class="eyebrow">{eyebrow}</div><h1>{spotlight_name}</h1><p class="tag">{tagline}</p></div><div class="mock"><div class="screen"><div class="label">CONCEPTUAL INTERFACE MOTION STUDY</div>{visual}</div></div><div class="chips"><span>DESIGNED WITH INTENTION</span><span>BUILT WITH CURIOSITY</span><span>REAL PROJECT · LIVE LINK</span></div></div></body></html>
    """
    components.html(reel_html, height=425, scrolling=False)
    st.markdown(f'<div class="card"><h3>{tagline}</h3><p>{copy}</p></div>', unsafe_allow_html=True)
    st.link_button("OPEN LIVE PROJECT ↗", project_url)
    st.caption("Visual integrity: this is an original animated concept preview for the selected project, not a screen recording of the deployed application.")
    st.link_button("Browse project repositories",GITHUB+"?tab=repositories")

st.markdown('<div id="skills"></div>',unsafe_allow_html=True)
section("05 / TECHNICAL TOOLKIT","A toolkit in progress.","Tools and concepts I have explored through study, coursework and project development.")
skills = [
    ("Programming","Python · OOP · problem solving","#ed4d2e"),
    ("Data & analytics","Pandas · NumPy · data cleaning · EDA","#304be8"),
    ("Machine learning","Scikit-learn · classification · regression · evaluation","#7950d8"),
    ("Web & backend","Streamlit · Flask · FastAPI · REST APIs","#138f83"),
    ("Databases & tools","SQLAlchemy · Supabase · Git · GitHub","#b77b16"),
    ("AI & research","AI application concepts · research workflows","#d34f83"),
]
cols=st.columns(3,gap="medium")
for col,(name,desc,accent) in zip(cols,skills):
    with col:
        st.markdown(f'<div class="skill" style="--accent:{accent}"><h3>{name}</h3><p>{desc}</p></div>',unsafe_allow_html=True)

st.markdown('<div id="journey"></div>',unsafe_allow_html=True)
section("06 / EXPERIENCE & COMMUNITY","Learning beyond the classroom.","Practical exposure, volunteering and structured technical learning that complement my academic studies.")
e1,e2=st.columns(2,gap="large")
with e1:
    st.markdown('<div class="card"><h3>Experience</h3><div class="timeline"><div class="event" style="--accent:#ed4d2e"><strong>Data Science Internship</strong><span>Four-month internship</span><p>Worked on data-science tasks involving the analysis of differences in student grades.</p></div><div class="event" style="--accent:#304be8"><strong>Independent project development</strong><span>Ongoing</span><p>Building and refining Python applications, data workflows and machine-learning projects.</p></div></div></div>',unsafe_allow_html=True)
with e2:
    st.markdown('<div class="card blue"><h3>Community & structured learning</h3><div class="timeline"><div class="event" style="--accent:#138f83"><strong>Alkhidmat Digital Volunteering</strong><span>Digital ambassador activities</span><p>Participating in digital awareness and online volunteering activities.</p></div><div class="event" style="--accent:#b77b16"><strong>Saylani Mass IT Training — AI & Data Science</strong><span>Structured learning programme</span><p>Developed learning experience across AI and data science topics, including working with datasets and practical exercises.</p></div></div></div>',unsafe_allow_html=True)

st.markdown('<div id="education"></div>',unsafe_allow_html=True)
section("07 / EDUCATION","Foundations for what’s next.","My academic focus combines mathematical reasoning, physical principles and computational thinking.")
x,y=st.columns(2,gap="large")
with x:
    st.markdown('<div class="card"><div class="kicker">CAMBRIDGE INTERNATIONAL</div><h3>A Level studies</h3><p>Mathematics · Physics · Computer Science</p></div>',unsafe_allow_html=True)
with y:
    st.markdown('<div class="card blue"><div class="kicker">CAMBRIDGE INTERNATIONAL</div><h3>O Level education</h3><p>Completed as a private candidate.</p></div>',unsafe_allow_html=True)
st.markdown('<div style="height:12px"></div>',unsafe_allow_html=True)
st.markdown('<div class="card green"><h3>Additional technical learning</h3><p>Saylani Mass IT Training — AI & Data Science learning programme, including dataset-based exercises and practical study.</p></div>',unsafe_allow_html=True)

section("08 / WHAT'S NEXT","Building towards deeper capability.","The interests connecting my studies, experiments and next projects.")
n1,n2,n3=st.columns(3,gap="medium")
for col,title,desc,style in [
    (n1,"AI & intelligent learning","Exploring useful AI experiences, educational tools and responsible product design",""),
    (n2,"Data systems","Strengthening data preparation, APIs, analytics and reliable workflows","blue"),
    (n3,"Software craft","Improving Python applications, interface design and end-to-end delivery","green"),
]:
    with col:
        st.markdown(f'<div class="card {style}"><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)

st.markdown('<div id="contact"></div>',unsafe_allow_html=True)
section("09 / CONTACT","Good ideas deserve to be built.","For collaboration, project discussions, learning opportunities or professional networking.")
st.markdown(f'<div class="contact"><div class="eyebrow" style="color:#d7ef65">MUHAMMAD RAFIQUE · RAFIQUEE</div><h2>Let’s make something useful.</h2><p>Explore my work, follow my learning journey or reach out through my professional profiles.</p><a class="action primary" href="{LINKEDIN}" target="_blank">CONNECT ON LINKEDIN ↗</a><a class="action" href="{GITHUB}" target="_blank">EXPLORE GITHUB ↗</a><a class="action" href="{EMAIL}">SEND AN EMAIL ↗</a></div>',unsafe_allow_html=True)
st.markdown('<div class="footer">© 2026 MUHAMMAD RAFIQUE · PORTFOLIO EDITION 2026 · DESIGNED WITH CURIOSITY.</div>',unsafe_allow_html=True)
