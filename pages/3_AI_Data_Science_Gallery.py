import streamlit as st
import streamlit.components.v1 as components
import base64

st.set_page_config(page_title="AI & Data Science Gallery | Muhammad Rafique", page_icon="✳", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
.stApp{background:linear-gradient(145deg,#11172d 0%,#1c2340 58%,#282544 100%);color:#f6f3eb;font-family:'DM Sans',sans-serif}
.block-container{max-width:1260px;padding:2rem 2rem 4rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;color:#fff!important;letter-spacing:-.045em}
p{color:#c4cbe0;line-height:1.75}
[data-testid="stSidebar"]{background:#10162a;border-right:1px solid #303957}
[data-testid="stSidebar"] a{color:#f7f4ec!important}
[data-testid="stSidebarNav"] a{color:#f7f4ec!important}
.kicker{font:500 10px 'DM Mono';letter-spacing:.17em;color:#d7ef65;text-transform:uppercase}
.hero{padding:34px;border:1px solid #ffffff24;border-radius:26px;background:radial-gradient(circle at 88% 12%,#7650d966,transparent 32%),linear-gradient(130deg,#202947,#171d35 68%,#34294d);position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;width:240px;height:240px;right:-65px;top:-80px;border:1px solid #ff765766;border-radius:50%;box-shadow:0 0 0 28px #ffffff08,0 0 0 60px #ffffff05;animation:orbit 24s linear infinite}
.hero h1{font-size:clamp(2.3rem,6vw,4.8rem);line-height:.98;max-width:820px;margin:15px 0}
.panel{padding:22px;border:1px solid #ffffff20;border-radius:19px;background:#ffffff0b;min-height:190px}
.cover{display:block;width:100%;height:150px;object-fit:cover;border-radius:13px;margin-bottom:17px;border:1px solid #ffffff2a}
.panel h3{font-size:1.2rem;margin:8px 0}
.panel p{font-size:12px}
.tag{display:inline-block;border:1px solid #ffffff2b;border-radius:99px;padding:6px 9px;margin:4px 4px 0 0;font:10px 'DM Mono';color:#e8eaf2}
.accent{height:4px;border-radius:8px;margin-bottom:17px}
div[data-testid="stSelectbox"]>div>div,div[data-testid="stTextInput"] input{background:#202947;color:#fff;border-color:#424d70}
[data-testid="stButton"] button{background:#ff6848;color:#fff;border:0;border-radius:10px;font-weight:800}
a{color:#d7ef65}
@keyframes orbit{to{transform:rotate(360deg)}}
@media(max-width:700px){.block-container{padding:1rem .8rem 3rem}.hero{padding:23px}.panel{min-height:0}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}}
</style>
""",unsafe_allow_html=True)

with st.sidebar:
 st.markdown("### MR. / MUHAMMAD RAFIQUE")
 st.caption("AI · DATA · SOFTWARE")
 st.page_link("main.py",label="⌂  Main portfolio")
 st.page_link("pages/1_Project_Lab.py",label="✳  Project Lab")
 st.page_link("pages/2_GitHub_Showcase.py",label="⌘  GitHub Showcase")
 st.page_link("pages/3_AI_Data_Science_Gallery.py",label="✦  AI & Data Science Gallery")
 st.page_link("pages/4_Project_Stories.py",label="▣  Project Stories")
 st.divider()
 st.markdown("[GitHub ↗](https://github.com/MuhammadRafiq215) · [LinkedIn ↗](https://www.linkedin.com/in/muhammad-rafique-ai)")
 st.markdown("[Email ↗](mailto:muhammadrafiqcoder@gmail.com)")


st.markdown('<div class="hero"><div class="kicker">MUHAMMAD RAFIQUE / RESEARCH & BUILD LOG</div><h1>AI ideas.<br>Data in motion.</h1><p style="max-width:700px">A curated gallery of applied learning projects across machine learning, data workflows and AI-oriented software. Explore the problem space, tools and available live builds.</p><div class="kicker">EXPLORE · QUESTION · EXPERIMENT · IMPROVE</div></div>',unsafe_allow_html=True)
st.write("")
projects = [
 {"name":"EduBridge AI","category":"AI & Education","status":"Live application","desc":"A research and learning prototype combining student-facing subject workspaces with transparent educational data-science and machine-learning explorations.","stack":["Python","Streamlit","Supabase","AI"],"live":"https://educationbridge-ai.streamlit.app/","repo":"https://github.com/MuhammadRafiq215/EduBridge-AI","focus":"Combining a curated offline learning library, student-facing study workspaces and transparent public-dataset research. The project README documents 721 knowledge cards and 1,519 labelled training examples across 14 categories in version 3.2.0.","steps":["Student-facing workspaces","Curated learning retrieval","Transparent ML research"],"color":"#ff7657"},
 {"name":"Thor-Dataflow","category":"Data Engineering","status":"Live application","desc":"A data workflow application for uploading datasets, exploring data and producing useful analytical outputs.","stack":["Python","CSV","Data analysis","Reporting"],"live":"https://muhammadrafique.pythonanywhere.com/","repo":"https://github.com/MuhammadRafiq215/Thor-Dataflow","focus":"A practical journey from a supplied CSV file to analysis and reporting.","steps":["Bring in data","Explore & analyse","Review outputs"],"color":"#7b91ff"},
 {"name":"FastAPI CSV Data Pipeline","category":"Data Engineering","status":"Project study","desc":"An API-based CSV processing project tested with a dataset containing 38,964 rows and 22 columns.","stack":["Python","FastAPI","Pandas","REST API"],"live":None,"repo":"https://github.com/MuhammadRafiq215?tab=repositories","focus":"Exploring API-based handling of structured tabular data.","steps":["CSV input","API processing","Structured output"],"color":"#31bca8"},
 {"name":"Used-Car Analysis & Model Training","category":"Machine Learning","status":"ML project","desc":"A project exploring used-car data, feature preparation and model training to investigate patterns in vehicle pricing.","stack":["Python","Pandas","NumPy","Scikit-learn"],"live":None,"repo":"https://github.com/MuhammadRafiq215?tab=repositories","focus":"Using structured vehicle data to explore features and modelling approaches.","steps":["Explore dataset","Prepare features","Train & review"],"color":"#e2a84d"},
 {"name":"Employee Attrition Predictor","category":"Machine Learning","status":"ML project","desc":"A predictive modelling project exploring employee data and factors associated with attrition.","stack":["Python","Pandas","Scikit-learn"],"live":None,"repo":"https://github.com/MuhammadRafiq215?tab=repositories","focus":"Exploring patterns in employee data through a machine-learning workflow.","steps":["Understand data","Explore patterns","Predictive modelling"],"color":"#db719b"},
 {"name":"Iris Flower Classification","category":"Machine Learning","status":"Learning project","desc":"A foundational supervised-learning project exploring classification with flower measurements.","stack":["Python","Pandas","Scikit-learn"],"live":None,"repo":"https://github.com/MuhammadRafiq215?tab=repositories","focus":"Practising a clear classification workflow with structured measurements.","steps":["Inspect features","Train classifier","Evaluate"],"color":"#b28aff"},
 {"name":"Car Classification & Gold Dataset Analysis","category":"Data Science","status":"Learning project","desc":"Explorations of structured datasets, classification workflows and practical analysis techniques.","stack":["Python","Pandas","Visualization"],"live":None,"repo":"https://github.com/MuhammadRafiq215?tab=repositories","focus":"Strengthening data exploration and classification fundamentals.","steps":["Load data","Explore patterns","Communicate findings"],"color":"#d88b55"},
]
c1,c2=st.columns([1,1.2],gap="medium")
with c1: category=st.selectbox("FILTER BY DISCIPLINE",["All disciplines"]+sorted({p["category"] for p in projects}))
with c2: query=st.text_input("SEARCH THE GALLERY",placeholder="Try Python, FastAPI, education, classification…")
filtered=[p for p in projects if category=="All disciplines" or p["category"]==category]
if query.strip():
 q=query.lower().strip()
 filtered=[p for p in filtered if q in " ".join([p["name"],p["category"],p["desc"]," ".join(p["stack"])]).lower()]
st.caption(f"{len(filtered)} projects shown · {len(projects)} curated entries")
for start in range(0,len(filtered),2):
 cols=st.columns(2,gap="large")
 for col,p in zip(cols,filtered[start:start+2]):
  with col:
   tags="".join(f'<span class="tag">{t}</span>' for t in p["stack"])
   svg=f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 330"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{p["color"]}"/><stop offset="1" stop-color="#171d35"/></linearGradient></defs><rect width="900" height="330" rx="24" fill="url(#g)"/><g stroke="#fff" stroke-opacity=".16"><path d="M0 82H900M0 165H900M0 248H900M150 0V330M300 0V330M450 0V330M600 0V330M750 0V330"/></g><circle cx="735" cy="95" r="125" fill="none" stroke="#fff" stroke-opacity=".3" stroke-width="3"/><circle cx="735" cy="95" r="85" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="2"/><rect x="60" y="55" width="220" height="220" rx="20" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".35"/><text x="88" y="185" fill="#fff" font-family="Arial" font-size="48" font-weight="700">MR.</text><text x="330" y="155" fill="#fff" font-family="Arial" font-size="29" font-weight="700">{p["category"].upper()}</text><text x="330" y="202" fill="#fff" fill-opacity=".82" font-family="Arial" font-size="19">PROJECT CONCEPT ARTWORK</text></svg>"""
   art=base64.b64encode(svg.encode("utf-8")).decode("ascii")
   st.markdown(f'<div class="panel"><img class="cover" src="data:image/svg+xml;base64,{art}" alt="{p["name"]} conceptual artwork"><div class="accent" style="background:{p["color"]}"></div><div class="kicker">{p["category"]} / {p["status"]}</div><h3>{p["name"]}</h3><p>{p["desc"]}</p>{tags}</div>',unsafe_allow_html=True)
   with st.expander("Explore project notes"):
    st.markdown("**Project focus**")
    st.write(p["focus"])
    st.markdown("**Workflow overview**")
    st.markdown("  →  ".join(p["steps"]))
    if p["live"]: st.link_button("OPEN LIVE APPLICATION ↗",p["live"],use_container_width=True)
    st.link_button("EXPLORE SOURCE ON GITHUB ↗",p["repo"],use_container_width=True)

st.divider()
st.markdown('<div class="kicker">A NOTE ON EVIDENCE</div><h2>Real work, clearly represented.</h2><p>Live links are provided where available. Other entries are learning or project studies, and their repository destinations open the GitHub project collection rather than implying a separate deployment. The workflow summaries describe project intent, not measured performance claims.</p>',unsafe_allow_html=True)
