from pathlib import Path
import base64
import streamlit as st

st.set_page_config(page_title="Muhammad Rafique | AI & Data Science", page_icon="✦", layout="wide", initial_sidebar_state="expanded")
ROOT = Path(__file__).resolve().parent
ART = ROOT / "assets" / "hero.svg"
GITHUB = "https://github.com/MuhammadRafiq215"
LINKEDIN = "https://www.linkedin.com/in/muhammad-rafique-ai"
EMAIL = "mailto:muhammadrafiqcoder@gmail.com"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--bg:#0b1110;--panel:#121d1a;--line:rgba(179,220,198,.15);--text:#f3f6ef;--muted:#aab9ae;--mint:#73e0b2;--green:#27bd8a;--gold:#f1c77a;--sage:#b9d6c4}
.stApp{background:radial-gradient(ellipse at 82% 5%,rgba(39,189,138,.17),transparent 30%),radial-gradient(ellipse at 8% 34%,rgba(241,199,122,.09),transparent 25%),linear-gradient(145deg,#0b1110,#0c1514 55%,#111b18);color:var(--text);font-family:'DM Sans',sans-serif}
header[data-testid="stHeader"]{background:transparent}#MainMenu,footer{visibility:hidden}
.block-container{max-width:1240px;padding-top:1.2rem;padding-bottom:3.5rem}
h1,h2,h3{font-family:'Manrope',sans-serif;color:var(--text);letter-spacing:-.045em}p{color:var(--muted);line-height:1.78}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#111d19,#0c1412 75%);border-right:1px solid var(--line)}
[data-testid="stSidebar"]>div{padding-top:1.4rem}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{font-size:12px}
[data-testid="stSidebar"] a{color:#c3d9cb!important;text-decoration:none!important;font-weight:700}
[data-testid="stSidebar"] a:hover{color:var(--mint)!important}
[data-testid="stSidebar"] [data-testid="stPageLink"] a{border:1px solid var(--line);border-radius:11px;padding:9px 12px;background:rgba(255,255,255,.035)}
.topbar{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 19px;border:1px solid var(--line);border-radius:18px;background:rgba(17,29,25,.8);backdrop-filter:blur(18px);margin-bottom:22px;box-shadow:0 14px 50px rgba(0,0,0,.2)}
.brand{font:800 15px Manrope;color:var(--text);letter-spacing:.04em}.brand span{color:var(--mint)}
.navlinks{display:flex;gap:17px;flex-wrap:wrap}.navlinks a{font-size:10px;text-decoration:none;color:var(--muted);font-weight:800;letter-spacing:.08em}.navlinks a:hover{color:var(--gold)}
.eyebrow,.kicker{font-size:10px;font-weight:800;letter-spacing:.22em;text-transform:uppercase;color:var(--mint)}
.hero{padding:40px 0 56px;animation:rise .8s ease both}.hero h1{font-size:clamp(3.1rem,6.8vw,6rem);line-height:.97;letter-spacing:-.078em;margin:18px 0 20px}
.gradient{background:linear-gradient(100deg,#f1c77a 0%,#73e0b2 52%,#d3e9d9 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:17px;max-width:700px;color:#c7d4cb;line-height:1.85}
.pills,.tags{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0}.pill,.tag{padding:7px 11px;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,.045);font-size:10px;font-weight:700;color:#e1eee5}
.btn{display:inline-block;text-decoration:none!important;padding:12px 16px;border-radius:12px;border:1px solid var(--line);background:rgba(255,255,255,.055);color:var(--text)!important;font-size:12px;font-weight:800;margin:3px 6px 3px 0;transition:.2s}
.btn.primary{background:linear-gradient(110deg,#27bd8a,#168a67);color:#07140f!important;border-color:transparent;box-shadow:0 8px 28px rgba(39,189,138,.2)}.btn:hover{filter:brightness(1.12);transform:translateY(-2px)}
.photo{position:relative;min-height:420px;border-radius:28px;border:1px solid rgba(115,224,178,.3);background:linear-gradient(145deg,#1a3028,#101a17 58%,#26342a);display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:0 25px 90px rgba(0,0,0,.3);animation:float 7s ease-in-out infinite}
.photo:after{content:'';position:absolute;inset:11px;border:1px solid rgba(255,255,255,.09);border-radius:20px;pointer-events:none}.photo img{width:100%;height:100%;min-height:420px;object-fit:cover}
.section{padding:57px 0 14px;scroll-margin-top:25px}.section-kicker{font-size:10px;font-weight:800;letter-spacing:.2em;color:var(--mint);text-transform:uppercase}
.section-title{font:800 clamp(2rem,4.4vw,3.35rem)/1.05 Manrope;letter-spacing:-.06em;margin:10px 0}.section-desc{max-width:740px;color:var(--muted);margin-bottom:24px}
.panel,.project,.skill,.cert{height:100%;padding:22px;border:1px solid var(--line);border-radius:22px;background:linear-gradient(145deg,rgba(25,42,34,.94),rgba(15,25,21,.96));box-shadow:0 14px 45px rgba(0,0,0,.14)}
.panel h3,.project h3,.skill h3,.cert h3{font-size:17px;margin:0 0 10px}.panel p,.project p,.skill p,.cert p{font-size:12px;margin:0}
.project{display:flex;flex-direction:column;gap:11px;min-height:265px;transition:transform .22s ease,border-color .22s ease,box-shadow .22s ease}
.project:hover{border-color:rgba(115,224,178,.5);transform:translateY(-5px);box-shadow:0 18px 48px rgba(0,0,0,.24)}
.project .type{font-size:9px;letter-spacing:.16em;text-transform:uppercase;color:var(--mint);font-weight:800}.project .tags{margin:0}.tag{font-size:9px;padding:5px 8px}.project a{font-size:11px;color:var(--gold);font-weight:800;text-decoration:none}
.project-icon{height:82px;border-radius:15px;background:linear-gradient(120deg,rgba(39,189,138,.18),rgba(241,199,122,.12),rgba(115,224,178,.13));border:1px solid rgba(179,220,198,.14);display:flex;align-items:center;justify-content:center;font:800 28px Manrope;color:#bdebd3;letter-spacing:-.08em}
.skill{padding:18px;min-height:132px}.skill h3{font-size:14px}.skill p{font-size:11px}.skillbar{height:5px;border-radius:8px;background:#293a32;margin-top:13px;overflow:hidden}.skillbar span{display:block;height:100%;border-radius:8px;background:linear-gradient(90deg,#27bd8a,#f1c77a);animation:fillbar 1.4s ease both}
.timeline{border-left:1px solid rgba(115,224,178,.55);padding-left:19px;margin-top:17px}.event{position:relative;padding:0 0 22px}.event:before{content:'';position:absolute;left:-24px;top:5px;width:9px;height:9px;border-radius:50%;background:#73e0b2;box-shadow:0 0 15px rgba(115,224,178,.55)}
.event strong{font-size:13px;color:var(--text);display:block}.event span{font-size:10px;color:var(--gold)}.event p{font-size:11px;margin:5px 0 0}
.edu{border:1px solid var(--line);border-radius:18px;padding:20px;background:var(--panel);height:100%}.edu strong{font:800 15px Manrope}.edu p{font-size:11px;margin:7px 0 0}
.cert{padding:19px;min-height:145px}.cert-mark{font:800 10px Manrope;letter-spacing:.16em;color:var(--mint);margin-bottom:16px}
.contact{padding:30px;border:1px solid rgba(115,224,178,.25);border-radius:24px;background:radial-gradient(ellipse at 90% 0%,rgba(39,189,138,.16),transparent 40%),linear-gradient(120deg,#1c3027,#15221c)}
.footer{border-top:1px solid var(--line);margin-top:55px;padding-top:20px;text-align:center;font-size:10px;color:var(--muted)}
.arch{display:flex;align-items:center;justify-content:center;gap:9px;flex-wrap:wrap;padding:19px;border:1px solid var(--line);border-radius:18px;background:rgba(15,25,21,.7)}.arch span{padding:10px 13px;border-radius:10px;background:#20352b;border:1px solid rgba(115,224,178,.18);font-size:10px;font-weight:800;color:#e3eee6}.arch b{color:#f1c77a;font-size:16px}
div[data-testid="stSelectbox"] label{color:#dce9df;font-size:11px;font-weight:800}div[data-testid="stSelectbox"]>div>div{background:#14221b;border-color:var(--line);color:#fff}
@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}@keyframes fillbar{from{width:0}to{width:var(--bar-width)}}
@media(max-width:760px){.navlinks{display:none}.hero{padding:20px 0 40px}.hero h1{font-size:3.15rem}.lead{font-size:15px}.photo,.photo img{min-height:285px}.topbar{margin-bottom:12px}.section{padding-top:42px}.project{min-height:230px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
with st.sidebar:
    st.markdown('<div style="font:800 21px Manrope;color:#f3f6ef;letter-spacing:-.05em">MR<span style="color:#73e0b2">.</span></div><div style="font-size:9px;letter-spacing:.2em;color:#9db6a5;font-weight:800;margin:2px 0 18px">PORTFOLIO / 2026</div>',unsafe_allow_html=True)
    st.markdown('<div style="padding:14px;border:1px solid rgba(179,220,198,.15);border-radius:15px;background:rgba(255,255,255,.035);margin-bottom:18px"><div style="font-weight:800;color:#f3f6ef">Muhammad Rafique</div><div style="font-size:11px;color:#aab9ae;margin-top:5px">A-Level Student · AI & Data Science</div><div style="font-size:10px;color:#73e0b2;margin-top:9px">● Building and learning</div></div>',unsafe_allow_html=True)
    st.markdown("**NAVIGATION**")
    for label,anchor in [("⌂  Overview","#top"),("✧  About","#about"),("▦  Projects","#projects"),("⌘  Skills","#skills"),("◷  Experience","#experience"),("▤  Education","#education"),("✉  Contact","#contact")]:
        st.markdown(f'<a href="{anchor}" style="display:block;padding:9px 10px;margin:4px 0;border-radius:9px;background:rgba(255,255,255,.025);font-size:12px">{label}</a>',unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("**EXPLORE MORE**")
    st.page_link("pages/1_Project_Lab.py",label="✦ Project Lab")
    st.page_link("pages/2_GitHub_Showcase.py",label="⌘ GitHub Showcase")
    st.markdown("---")
    st.markdown(f'<a href="{GITHUB}" target="_blank">GitHub ↗</a><br><a href="{LINKEDIN}" target="_blank">LinkedIn ↗</a><br><a href="{EMAIL}">Email ↗</a>',unsafe_allow_html=True)
st.markdown('<meta name="description" content="Muhammad Rafique — A-Level student exploring Artificial Intelligence, Data Science and software engineering. Explore projects, skills and experience."><meta name="theme-color" content="#0b1110">', unsafe_allow_html=True)

def heading(number, title, description):
    st.markdown(f'<div class="section"><div class="section-kicker">{number}</div><div class="section-title">{title}</div><div class="section-desc">{description}</div></div>', unsafe_allow_html=True)

def project_card(item):
    title, kind, description, tech, url, mark = item
    tags = "".join(f'<span class="tag">{tag}</span>' for tag in tech)
    link = f'<a href="{url}" target="_blank" rel="noopener">Open live project ↗</a>' if url else f'<a href="{GITHUB}?tab=repositories" target="_blank" rel="noopener">Explore related repositories ↗</a>'
    st.markdown(f'<div class="project"><div class="project-icon">{mark}</div><div class="type">{kind}</div><h3>{title}</h3><p>{description}</p><div class="tags">{tags}</div>{link}</div>', unsafe_allow_html=True)

st.markdown('<div id="top"></div><div class="topbar"><div class="brand">MR<span>.</span> &nbsp; MUHAMMAD RAFIQUE</div><div class="navlinks"><a href="#about">ABOUT</a><a href="#projects">PROJECTS</a><a href="#skills">SKILLS</a><a href="#experience">EXPERIENCE</a><a href="#education">EDUCATION</a><a href="#contact">CONTACT</a></div></div>', unsafe_allow_html=True)
nav_a, nav_b = st.columns([1, 1], gap="small")
with nav_a:
    st.page_link("pages/1_Project_Lab.py", label="✦ Explore Project Lab")
with nav_b:
    st.page_link("pages/2_GitHub_Showcase.py", label="⌘ GitHub Showcase")
left, right = st.columns([1.5, 0.9], gap="large", vertical_alignment="center")
with left:
    st.markdown(f'<div class="hero"><div class="eyebrow">A-LEVEL STUDENT &nbsp;·&nbsp; AI & DATA SCIENCE &nbsp;·&nbsp; DEVELOPER</div><h1>Curiosity into<br><span class="gradient">real-world code.</span></h1><div class="lead">I’m Muhammad Rafique — an A-Level student exploring Artificial Intelligence, Data Science and software engineering. I learn by building practical projects, experimenting with data and turning ideas into useful digital products.</div><div class="pills"><span class="pill">Mathematics</span><span class="pill">Physics</span><span class="pill">Computer Science</span><span class="pill">Python</span><span class="pill">AI & Machine Learning</span><span class="pill">Data Analysis</span></div><a class="btn primary" href="#projects">Explore selected work ↗</a><a class="btn" href="{GITHUB}" target="_blank" rel="noopener">GitHub ↗</a><a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a><p style="font-size:11px;margin-top:15px">Learn deliberately. Build thoughtfully. Keep improving.</p></div>', unsafe_allow_html=True)
with right:
    if ART.exists():
        art_data = base64.b64encode(ART.read_bytes()).decode("utf-8")
        st.markdown(f'<div class="photo"><img src="data:image/svg+xml;base64,{art_data}" alt="Illustration of a young developer coding at a laptop in a futuristic workspace"></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="photo"><div class="project-icon">MR.</div></div>', unsafe_allow_html=True)

st.markdown('<div id="about"></div>', unsafe_allow_html=True)
heading("01 / About", "A builder’s mindset.", "A combination of academic study, independent learning and hands-on technology projects.")
a,b=st.columns([1.15,.85],gap="large")
with a:
    st.markdown('<div class="panel"><h3>Who I am</h3><p>I am an A-Level student with a growing passion for Artificial Intelligence, Data Science and software engineering. My learning journey combines formal study, independent exploration and practical application development across Python, data analysis and machine learning.</p><br><p>I believe strong technology is built through curiosity, careful problem-solving and consistent experimentation. That is why I focus on creating projects, documenting what I learn and improving each version.</p><br><p>My long-term direction is to study computing and artificial intelligence, deepen my technical foundations and contribute to useful, responsible technology.</p></div>',unsafe_allow_html=True)
with b:
    st.markdown('<div class="panel"><h3>What drives my work</h3><p><b style="color:#c4b5fd">01 · Learn</b><br>Strengthen foundations in mathematics, computing and AI.</p><br><p><b style="color:#8be9ff">02 · Build</b><br>Turn ideas into working applications and data-driven tools.</p><br><p><b style="color:#f0a6ff">03 · Contribute</b><br>Use technology, collaboration and education to create positive impact.</p></div>',unsafe_allow_html=True)

st.markdown('<div id="projects"></div>',unsafe_allow_html=True)
heading("02 / Selected work","Built, tested, and evolving.","A selection of applications, data projects and machine-learning experiments. Open the live builds or explore the code behind my work.")
projects=[
("EduBridge AI","AI · EdTech · Live","An AI-powered education platform designed to support learners through subject-focused assistance, learning navigation and research-oriented tools.",["Python","Streamlit","Supabase","AI","APIs"],"https://educationbridge-ai.streamlit.app/","EDU"),
("Thor-Dataflow","Data workflows · Live","A data workflow application for uploading datasets, performing analysis and turning structured data into useful outputs.",["Python","Data processing","Analytics"],"https://muhammadrafique.pythonanywhere.com/","DATA"),
("Student Management System","Application development · Live","A web-based student management solution designed to organize student information and simplify academic administration workflows.",["Python","Streamlit","Application design"],"https://student-manaagement-system.streamlit.app/","SMS"),
("FastAPI CSV Data Pipeline","Backend · Data processing","An API-based CSV processing pipeline tested with a dataset containing 38,964 rows and 22 columns.",["Python","FastAPI","Pandas","REST API"],None,"API"),
("Used-Car Analysis & Model Training","Data science · ML","A project exploring used-car data, feature preparation and model training to investigate patterns in vehicle pricing.",["Python","Pandas","NumPy","Scikit-learn"],None,"ML"),
("Employee Attrition Predictor","Machine learning","A predictive modelling project exploring employee data and factors associated with attrition, from preparation through model experimentation.",["Python","Pandas","Scikit-learn"],None,"AI"),
("Iris Flower Classification","ML · Classification","A foundational classification project using flower measurements to explore supervised learning and model evaluation.",["Python","Pandas","Scikit-learn"],None,"IRIS"),
("Car Classification & Gold Dataset Analysis","Data analysis · ML","Learning projects exploring structured datasets, classification workflows and practical data analysis techniques.",["Python","Pandas","Visualization","ML"],None,"DS"),
]
filter_options=["All projects","Live applications","AI & machine learning","Data & backend"]
selected_filter=st.selectbox("Explore by focus",filter_options)
if selected_filter=="Live applications": visible=[p for p in projects if p[4]]
elif selected_filter=="AI & machine learning": visible=[p for p in projects if any(k in p[1].lower() for k in ("ai","machine","ml")) or p[5] in ("ML","AI","IRIS")]
elif selected_filter=="Data & backend": visible=[p for p in projects if any(k in p[1].lower() for k in ("data","backend")) or p[5] in ("DATA","API","DS")]
else: visible=projects
for start in range(0,len(visible),2):
    c1,c2=st.columns(2,gap="large")
    for col,item in zip((c1,c2),visible[start:start+2]):
        with col: project_card(item)
with st.expander("How selected projects are structured",expanded=False):
    st.markdown("**EduBridge AI — simplified product flow**")
    st.markdown('<div class="arch"><span>Student</span><b>→</b><span>Streamlit interface</span><b>→</b><span>AI & learning tools</span><b>→</b><span>Supabase / external data</span></div>',unsafe_allow_html=True)
    st.markdown("**Data pipeline — simplified processing flow**")
    st.markdown('<div class="arch"><span>CSV upload</span><b>→</b><span>Validation</span><b>→</b><span>Data processing</span><b>→</b><span>Analysis & output</span></div>',unsafe_allow_html=True)
    st.caption("These are high-level portfolio diagrams, not claims that every project uses an identical internal architecture.")

st.markdown('<div id="skills"></div>',unsafe_allow_html=True)
heading("03 / Technical toolkit","Tools behind the work.","A growing toolkit developed through coursework, experimentation and project-based practice.")
skills=[("Programming","Python · SQL fundamentals · OOP · Problem solving",82),("Data & analytics","Pandas · NumPy · Data cleaning · EDA · CSV workflows",78),("Machine learning","Scikit-learn · Classification · Regression · Evaluation",66),("Web & backend","Streamlit · Flask · FastAPI · REST APIs · HTML/CSS",73),("Databases & tools","SQLAlchemy · Supabase · Git · GitHub · Notebooks",65),("AI & research","AI application concepts · Prompt design · Research workflows",62)]
skill_cols=st.columns(3,gap="medium")
for i,(name,description,level) in enumerate(skills):
    with skill_cols[i%3]:
        st.markdown(f'<div class="skill"><h3>{name}</h3><p>{description}</p><div class="skillbar"><span style="width:{level}%;--bar-width:{level}%"></span></div></div>',unsafe_allow_html=True)
st.caption("Bars are self-assessed indicators of current familiarity, not test scores or professional proficiency ratings.")

st.markdown('<div id="experience"></div>',unsafe_allow_html=True)
heading("04 / Experience & community","Learning beyond the classroom.","Practical exposure through internships, volunteering and structured technology training.")
e1,e2=st.columns(2,gap="large")
with e1:
    st.markdown('<div class="panel"><h3>Professional experience</h3><div class="timeline"><div class="event"><strong>Company Internship</strong><span>Multi-month experience</span><p>Practical exposure to website-related work, AI tasks and data analysis.</p></div><div class="event"><strong>Capsic Internship</strong><span>Two-month internship</span><p>Additional workplace exposure and practical learning through an internship experience.</p></div><div class="event"><strong>Call-centre Internship</strong><span>Workplace experience</span><p>Experience in a professional environment alongside exposure to website, AI and data-related tasks.</p></div></div></div>',unsafe_allow_html=True)
with e2:
    st.markdown('<div class="panel"><h3>Community & learning</h3><div class="timeline"><div class="event"><strong>Alkhidmat Digital Ambassador</strong><span>Digital volunteering</span><p>Supporting digital awareness and online campaign activities through volunteering.</p></div><div class="event"><strong>Saylani / SMIT — AI & Data Science</strong><span>Class component completed</span><p>Completed the class component of an AI and Data Science learning programme.</p></div><div class="event"><strong>Independent project learning</strong><span>Ongoing</span><p>Building Python, data science and AI projects while continuing A-Level studies.</p></div></div></div>',unsafe_allow_html=True)

st.markdown('<div id="education"></div>',unsafe_allow_html=True)
heading("05 / Education","Foundations for what’s next.","My current academic focus combines mathematical reasoning, physical principles and computational thinking.")
x,y=st.columns(2,gap="large")
with x: st.markdown('<div class="edu"><strong>Cambridge International A Levels</strong><p>Current studies</p><p>Mathematics · Physics · Computer Science</p></div>',unsafe_allow_html=True)
with y: st.markdown('<div class="edu"><strong>Cambridge O Levels</strong><p>Completed as a private candidate</p><p>Cambridge International education</p></div>',unsafe_allow_html=True)
st.markdown('<div style="height:12px"></div><div class="edu"><strong>Additional technical learning</strong><p>Artificial Intelligence & Data Science training — Saylani Mass IT Training (SMIT).</p></div>',unsafe_allow_html=True)

heading("06 / Certifications & workshops","A habit of continuous learning.","Selected learning experiences and certificates.")
certs=[("HP","HP learning and skills certificate","01"),("Kaggle","Kaggle learning certificate","02"),("TED-Ed","TED-Ed Idea Workshop","03"),("Saylani / SMIT","AI & Data Science training","04")]
cert_cols=st.columns(4,gap="small")
for col,(name,detail,number) in zip(cert_cols,certs):
    with col: st.markdown(f'<div class="cert"><div class="cert-mark">LEARNING RECORD / {number}</div><h3>{name}</h3><p>{detail}</p></div>',unsafe_allow_html=True)

st.markdown('<div id="contact"></div>',unsafe_allow_html=True)
heading("07 / Contact","Let’s connect and build.","For collaboration, project discussions, learning opportunities or professional networking.")
st.markdown(f'<div class="contact"><div class="eyebrow">MUHAMMAD RAFIQUE · RAFIQUEE</div><h2 style="font:800 32px Manrope;color:#f5f7ff;margin:12px 0">Good ideas deserve to be built.</h2><p>Explore my work, follow my learning journey or reach out through my professional profiles.</p><a class="btn primary" href="{LINKEDIN}" target="_blank" rel="noopener">Connect on LinkedIn ↗</a><a class="btn" href="{GITHUB}" target="_blank" rel="noopener">Explore GitHub ↗</a><a class="btn" href="{EMAIL}">Send an email ↗</a></div>',unsafe_allow_html=True)
st.markdown('<div class="footer">© 2026 Muhammad Rafique · Designed with curiosity. Built with intention.</div>',unsafe_allow_html=True)
