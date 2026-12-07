from pathlib import Path
import base64
import streamlit as st

st.set_page_config(page_title="Muhammad Rafique | AI & Data", page_icon="✦", layout="wide", initial_sidebar_state="collapsed")
ROOT=Path(__file__).resolve().parent
ART=ROOT/"assets"/"hero.svg"
GITHUB="https://github.com/MuhammadRafiq215"
LINKEDIN="https://www.linkedin.com/in/muhammad-rafique-ai"
EMAIL="mailto:muhammadrafiqcoder@gmail.com"

CSS="""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--bg:#0b0e13;--panel:#141b25;--line:rgba(255,255,255,.09);--text:#f3f5f8;--muted:#a8b2bf;--gold:#e9b75b;--cyan:#78d7d0;--violet:#a99aff}
.stApp{background:radial-gradient(ellipse at 85% 4%,rgba(120,215,208,.11),transparent 30%),radial-gradient(ellipse at 5% 25%,rgba(169,154,255,.10),transparent 28%),var(--bg);color:var(--text);font-family:'DM Sans',sans-serif}
header[data-testid="stHeader"]{background:transparent}#MainMenu,footer{visibility:hidden}
.block-container{max-width:1160px;padding-top:1.2rem;padding-bottom:3rem}
h1,h2,h3{font-family:'Manrope',sans-serif;color:var(--text);letter-spacing:-.045em}
p{color:var(--muted);line-height:1.75}
.topbar{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:14px 18px;border:1px solid var(--line);border-radius:17px;background:rgba(20,27,37,.86);margin-bottom:35px}
.brand{font:800 15px Manrope;color:var(--text)}.brand span{color:var(--gold)}
.navlinks{display:flex;gap:16px;flex-wrap:wrap}.navlinks a{font-size:11px;text-decoration:none;color:var(--muted);font-weight:700}.navlinks a:hover{color:var(--gold)}
.eyebrow,.kicker{font-size:10px;font-weight:800;letter-spacing:.22em;text-transform:uppercase;color:var(--gold)}
.hero{padding:50px 0 65px}.hero h1{font-size:clamp(3.2rem,7.5vw,6.2rem);line-height:.95;letter-spacing:-.075em;margin:17px 0}
.gold{color:var(--gold)}.cyan{color:var(--cyan)}.lead{font-size:17px;max-width:700px;color:#b9c3cf}
.pills,.actions,.tags{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0}
.pill,.tag{padding:7px 11px;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,.04);font-size:10px;font-weight:700;color:#dce4eb}
.btn{display:inline-block;text-decoration:none;padding:12px 16px;border-radius:11px;border:1px solid var(--line);background:var(--panel);color:var(--text);font-size:12px;font-weight:800;margin:3px 5px 3px 0}
.btn.primary{background:var(--gold);color:#17130c;border-color:var(--gold)}.btn:hover{filter:brightness(1.12);transform:translateY(-1px)}
.photo{min-height:330px;border-radius:28px;border:1px solid rgba(233,183,91,.35);background:linear-gradient(145deg,#273849,#151c29 60%,#49361f);display:flex;align-items:center;justify-content:center;overflow:hidden}
.photo img{width:100%;height:100%;min-height:330px;object-fit:cover}.initials{font:800 100px Manrope;color:var(--gold);letter-spacing:-.1em}
.section{padding:58px 0 14px;scroll-margin-top:25px}.section-kicker{font-size:10px;font-weight:800;letter-spacing:.2em;color:var(--cyan);text-transform:uppercase}
.section-title{font:800 clamp(2rem,4.4vw,3.4rem)/1.05 Manrope;letter-spacing:-.06em;margin:9px 0}.section-desc{max-width:720px;color:var(--muted);margin-bottom:24px}
.panel,.project{height:100%;padding:22px;border:1px solid var(--line);border-radius:21px;background:linear-gradient(145deg,#192331,#111720)}
.panel h3,.project h3{font-size:18px;margin:0 0 9px}.panel p,.project p{font-size:12px;margin:0}
.project{display:flex;flex-direction:column;gap:11px;min-height:230px}.project:hover{border-color:rgba(233,183,91,.55);transform:translateY(-2px);transition:.2s}
.project .type{font-size:9px;letter-spacing:.15em;text-transform:uppercase;color:var(--cyan);font-weight:800}
.project .tags{margin:0}.tag{font-size:9px;padding:5px 8px}.project a{font-size:11px;color:var(--gold);font-weight:800;text-decoration:none}
.skill{padding:18px;border:1px solid var(--line);border-radius:17px;background:var(--panel);height:100%}.skill h3{font-size:14px;margin:0 0 8px}.skill p{font-size:11px;margin:0}
.timeline{border-left:1px solid rgba(233,183,91,.45);padding-left:18px;margin-top:15px}.event{position:relative;padding:0 0 20px}.event:before{content:'';position:absolute;left:-23px;top:5px;width:9px;height:9px;border-radius:50%;background:var(--gold)}.event strong{font-size:13px;color:var(--text);display:block}.event span{font-size:10px;color:var(--cyan)}.event p{font-size:11px;margin:4px 0 0}
.edu{border:1px solid var(--line);border-radius:17px;padding:19px;background:var(--panel)}.edu strong{font:800 15px Manrope}.edu p{font-size:11px;margin:6px 0 0}
.contact{padding:27px;border:1px solid rgba(120,215,208,.22);border-radius:22px;background:linear-gradient(120deg,#242c3a,#17262c)}
.footer{border-top:1px solid var(--line);margin-top:55px;padding-top:20px;text-align:center;font-size:10px;color:var(--muted)}
@media(max-width:700px){.navlinks{display:none}.hero{padding-top:20px}.hero h1{font-size:3.3rem}.photo,.photo img{min-height:260px}}
"""
st.markdown(f"<style>{CSS}</style>",unsafe_allow_html=True)

def heading(no,title,desc):
 st.markdown(f'<div class="section"><div class="section-kicker">{no}</div><div class="section-title">{title}</div><div class="section-desc">{desc}</div></div>',unsafe_allow_html=True)
def project(title,kind,desc,tech,url=None,label="View project ↗"):
 label=label or "View project ↗"
 tags="".join(f'<span class="tag">{t}</span>' for t in tech)
 link=f'<a href="{url}" target="_blank">{label}</a>' if url else '<span style="font-size:10px;color:#a8b2bf">Project details available on request</span>'
 st.markdown(f'<div class="project"><div class="type">{kind}</div><h3>{title}</h3><p>{desc}</p><div class="tags">{tags}</div>{link}</div>',unsafe_allow_html=True)

st.markdown(f'<div class="topbar"><div class="brand">MR<span>.</span> MUHAMMAD RAFIQUE</div><div class="navlinks"><a href="#about">ABOUT</a><a href="#projects">PROJECTS</a><a href="#skills">SKILLS</a><a href="#experience">EXPERIENCE</a><a href="#education">EDUCATION</a><a href="#contact">CONTACT</a></div></div>',unsafe_allow_html=True)

left,right=st.columns([1.55,.85],gap="large",vertical_alignment="center")
with left:
 st.markdown(f'<div class="hero"><div class="eyebrow">A-Level Student · AI & Data Science · Developer</div><h1>Curious mind.<br><span class="gold">Practical builder.</span><br><span class="cyan">Future-focused.</span></h1><div class="lead">I’m Muhammad Rafique — an A-Level student exploring Artificial Intelligence, Data Science and software engineering. I learn by building practical projects, experimenting with data and turning ideas into useful digital products.</div><div class="pills"><span class="pill">Mathematics</span><span class="pill">Computer Science</span><span class="pill">Python</span><span class="pill">AI & Machine Learning</span><span class="pill">Data Analysis</span></div><a class="btn primary" href="#projects">Explore my work ↗</a><a class="btn" href="{GITHUB}" target="_blank">GitHub ↗</a><a class="btn" href="{LINKEDIN}" target="_blank">LinkedIn ↗</a><p style="font-size:11px;margin-top:15px">Learning, building and exploring what technology can make possible.</p></div>',unsafe_allow_html=True)
with right:
 if ART.exists():
  art_data=base64.b64encode(ART.read_bytes()).decode("utf-8")
  st.markdown(f'<div class="photo"><img src="data:image/svg+xml;base64,{art_data}" alt="Illustration of a young developer coding on a laptop"></div>',unsafe_allow_html=True)
 else: st.markdown('<div class="photo"><div class="initials">MR.</div></div>',unsafe_allow_html=True)

st.markdown('<div id="about"></div>',unsafe_allow_html=True)
heading("01 / About","A learner who builds.","My path combines formal study, independent learning and hands-on technology projects.")
a,b=st.columns([1.15,.85],gap="large")
with a: st.markdown('<div class="panel"><h3>My story</h3><p>I am an A-Level student with a growing passion for Artificial Intelligence, Data Science and software engineering. My learning journey combines academic study, independent exploration and practical application development across Python, data analysis and machine learning.</p><br><p>I believe strong technology is built through curiosity, careful problem-solving and consistent experimentation. That is why I focus on creating projects, documenting what I learn and improving each version.</p><br><p>My long-term direction is to study computing and artificial intelligence, deepen my technical foundations and contribute to useful, responsible technology.</p></div>',unsafe_allow_html=True)
with b: st.markdown('<div class="panel"><h3>What drives me</h3><p><b style="color:#e9b75b">01 · Learning</b><br>Building strong foundations in mathematics, computing and AI.</p><br><p><b style="color:#78d7d0">02 · Creating</b><br>Turning ideas into working applications and data-driven tools.</p><br><p><b style="color:#a99aff">03 · Contributing</b><br>Using technology, collaboration and education to create positive impact.</p></div>',unsafe_allow_html=True)

st.markdown('<div id="projects"></div>',unsafe_allow_html=True)
heading("02 / Selected Work","Projects, not just promises.","A selection of applications, data projects and machine-learning experiments. Each project is a step in learning how to design, build and improve useful software.")
projects=[
("EduBridge AI","AI · EdTech · Live","An AI-powered education platform designed to support learners through subject-focused assistance, learning navigation and research-oriented tools.",["Python","Streamlit","Supabase","AI","APIs"],"https://educationbridge-ai.streamlit.app/","Open live application ↗"),
("Thor-Dataflow","Data engineering · Live application","A data workflow application for uploading datasets, performing analysis and turning structured data into useful outputs.",["Python","Data Processing","Analytics"],"https://muhammadrafique.pythonanywhere.com/","Open live application ↗"),
("Student Management System","Application development · Live","A web-based student management solution designed to organize student information and simplify essential academic administration workflows.",["Python","Streamlit","Application Development"],"https://student-manaagement-system.streamlit.app/","Open live application ↗"),
("FastAPI CSV Data Pipeline","Backend · Data processing","A CSV-processing pipeline tested on a dataset containing 38,964 rows and 22 columns, demonstrating API-based data handling and structured processing.",["Python","FastAPI","Pandas","REST API"],None,None),
("Used-Car Dataset Analysis & Model Training","Data science · ML","A project exploring used-car data, preparing features and training models to investigate patterns in vehicle pricing.",["Python","Pandas","NumPy","Scikit-learn"],"https://github.com/MuhammadRafiq215/Used-Car-Dataset-Analysis-and-Model-Training",None),
("Employee Attrition Predictor","Machine learning","A predictive modelling project exploring employee data and factors associated with attrition, from data preparation through model experimentation.",["Python","Pandas","Scikit-learn","ML"],"https://github.com/MuhammadRafiq215/EmployeeAttritionPredictor",None),
("Iris Flower Classification","ML · Classification","A foundational classification project using flower measurements to explore supervised learning and model evaluation.",["Python","Pandas","Scikit-learn"],None,None),
("Car Classification & Gold Dataset Analysis","Data analysis · ML","Learning projects exploring structured datasets, classification workflows and practical data analysis techniques.",["Python","Pandas","Visualization","ML"],None,None),
]
for start in range(0,len(projects),2):
 c1,c2=st.columns(2,gap="large")
 for col,item in zip((c1,c2),projects[start:start+2]):
  with col: project(*item)

st.markdown('<div id="skills"></div>',unsafe_allow_html=True)
heading("03 / Technical Toolkit","Tools I’m learning and using.","My toolkit is growing through coursework, experimentation and project-based practice.")
skills=[("Programming","Python · SQL fundamentals · Object-oriented programming · Problem solving"),("Data & Analytics","Pandas · NumPy · Data cleaning · Exploratory data analysis · CSV workflows"),("Machine Learning","Scikit-learn · Classification · Regression · Model evaluation"),("Web & Backend","Streamlit · Flask · FastAPI · REST APIs · HTML/CSS fundamentals"),("Databases & Tools","SQLAlchemy · Supabase · Git · GitHub · Jupyter / Colab"),("AI & Research","AI application concepts · Prompt design · Research workflows · Responsible AI")]
cols=st.columns(3,gap="medium")
for i,(name,desc) in enumerate(skills):
 with cols[i%3]: st.markdown(f'<div class="skill"><h3>{name}</h3><p>{desc}</p></div>',unsafe_allow_html=True)

st.markdown('<div id="experience"></div>',unsafe_allow_html=True)
heading("04 / Experience & Community","Learning beyond the classroom.","Practical exposure through internships, volunteering and structured technology training.")
e1,e2=st.columns(2,gap="large")
with e1:
 st.markdown('<div class="panel"><h3>Professional experience</h3><div class="timeline"><div class="event"><strong>Company Internship</strong><span>Multi-month internship</span><p>Practical exposure to website-related work, AI tasks and data analysis.</p></div><div class="event"><strong>Capsic Internship</strong><span>Two-month internship</span><p>Additional workplace exposure and practical learning through an internship experience.</p></div><div class="event"><strong>Call-centre Internship</strong><span>Workplace experience</span><p>Experience in a professional environment alongside exposure to website, AI and data-related tasks.</p></div></div></div>',unsafe_allow_html=True)
with e2:
 st.markdown('<div class="panel"><h3>Community & learning</h3><div class="timeline"><div class="event"><strong>Alkhidmat Digital Ambassador</strong><span>Digital volunteering</span><p>Supporting digital awareness and online campaign activities through volunteering.</p></div><div class="event"><strong>Saylani / SMIT — AI & Data Science</strong><span>Class component completed</span><p>Completed the class component of an AI and Data Science learning programme.</p></div><div class="event"><strong>Independent project learning</strong><span>Ongoing</span><p>Building Python, data science and AI projects while continuing A-Level studies.</p></div></div></div>',unsafe_allow_html=True)

st.markdown('<div id="education"></div>',unsafe_allow_html=True)
heading("05 / Education","Strong foundations. Bigger questions.","My current academic focus is developing mathematical reasoning and computational thinking.")
x,y=st.columns(2,gap="large")
with x: st.markdown('<div class="edu"><strong>Cambridge International A Levels</strong><p>Current studies · Mathematics and Computer Science</p><p>Mathematics · Computer Science</p></div>',unsafe_allow_html=True)
with y: st.markdown('<div class="edu"><strong>Cambridge O Levels</strong><p>Completed as a private candidate</p><p>Cambridge International education</p></div>',unsafe_allow_html=True)
st.markdown('<div style="height:12px"></div><div class="edu"><strong>Additional technical learning</strong><p>Artificial Intelligence & Data Science training — Saylani Mass IT Training (SMIT), Karachi.</p></div>',unsafe_allow_html=True)

heading("06 / Certifications & Workshops","A habit of continuous learning.","Selected learning experiences and certificates.")
certs=[("HP","HP learning and skills certificate"),("Kaggle","Kaggle learning certificate"),("TED-Ed","TED-Ed Idea Workshop"),("Saylani / SMIT","AI & Data Science training")]
cc=st.columns(4,gap="small")
for col,(name,detail) in zip(cc,certs):
 with col: st.markdown(f'<div class="skill"><h3>{name}</h3><p>{detail}</p></div>',unsafe_allow_html=True)

st.markdown('<div id="contact"></div>',unsafe_allow_html=True)
heading("07 / Contact","Let’s connect and build.","For collaboration, project discussions, learning opportunities or professional networking.")
st.markdown(f'<div class="contact"><div class="eyebrow">Muhammad Rafique · Rafiquee</div><h2 style="font:800 30px Manrope;color:#f3f5f8;margin:12px 0">Ideas become meaningful when we build them.</h2><p>Explore my work, follow my learning journey or reach out through my professional profiles.</p><a class="btn primary" href="{LINKEDIN}" target="_blank">Connect on LinkedIn ↗</a><a class="btn" href="{GITHUB}" target="_blank">Explore GitHub ↗</a><a class="btn" href="{EMAIL}">Send an email ↗</a></div>',unsafe_allow_html=True)
st.markdown('<div class="footer">© 2026 Muhammad Rafique · Designed with purpose, built with curiosity.</div>',unsafe_allow_html=True)
