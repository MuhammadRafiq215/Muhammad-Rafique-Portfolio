import streamlit as st
import base64

st.set_page_config(page_title="Project Stories | Muhammad Rafique", page_icon="✳", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
.stApp{background:linear-gradient(145deg,#f5eee5,#ecebfa 65%,#e7f3f0);color:#171923;font-family:'DM Sans',sans-serif}
.block-container{max-width:1200px;padding:2rem 2rem 4rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;color:#171923!important;letter-spacing:-.05em}
p{color:#555c6d;line-height:1.75}
[data-testid="stSidebar"]{background:#171d35}
[data-testid="stSidebar"] a{color:#f7f4ec!important}
.kicker{font:500 10px 'DM Mono';letter-spacing:.16em;color:#ed5636}
.story-cover{display:block;width:100%;max-height:260px;object-fit:cover;border-radius:18px;margin:20px 0;border:1px solid #ffffff30}
.story{padding:28px;border-radius:24px;background:linear-gradient(130deg,#171d35,#292e52 72%,#413153);color:#fff;border:1px solid #ffffff20;box-shadow:0 18px 55px #22233b20}
.story h2{color:#fff!important;font-size:clamp(2rem,5vw,3.8rem);margin:10px 0}
.story p{color:#d6dced}
.tag{display:inline-block;padding:7px 10px;margin:4px;border:1px solid #ffffff35;border-radius:99px;color:#f3f4f8;font:10px 'DM Mono'}
.note{padding:17px;border-radius:15px;background:#ffffff0d;border:1px solid #ffffff20;color:#e2e7f3;font-size:12px}
div[data-testid="stSelectbox"]>div>div{background:#fff;color:#171923}
[data-testid="stButton"] button{background:#f05a38;color:white;border:0;border-radius:10px;font-weight:800}
@media(max-width:700px){.block-container{padding:1rem .8rem 3rem}.story{padding:21px}}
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

st.markdown('<div class="kicker">MUHAMMAD RAFIQUE / SELECTED PROJECT STORIES</div><h1>From idea to implementation.</h1><p style="max-width:760px">A closer look at the thinking behind selected applications and technical studies. Each story separates the problem space, intended workflow and evidence available today.</p>',unsafe_allow_html=True)

stories={
"EduBridge AI":{
 "category":"AI × EDUCATION","title":"A more connected learning experience.","summary":"EduBridge AI is an education-focused research and learning prototype combining subject workspaces, curated learning resources and transparent machine-learning research.","problem":"The project explores a subject-centred learning experience alongside transparent educational data-science research. Its README documents a curated offline library and a public-dataset modelling workflow.","approach":["Organise the student-facing experience around subject workspaces.","Use a curated offline knowledge library and retrieval-based support for supported topics.","Present public-dataset experiments and model comparisons with documented limitations."],"stack":["Python 3.12+","Streamlit","Supabase","scikit-learn"],"live":"https://educationbridge-ai.streamlit.app/","repo":"https://github.com/MuhammadRafiq215/EduBridge-AI","color":"#ff7657","evidence":"The source README documents 721 knowledge cards and 1,519 labelled training examples across 14 categories in version 3.2.0. EduBridge is a research and learning prototype, not a student diagnosis, grading, admissions, ranking or intervention system."},
"Thor-Dataflow":{
 "category":"DATA × WORKFLOWS","title":"A practical path from CSV to insight.","summary":"Thor-Dataflow is a data workflow application focused on uploading datasets, exploring data and producing useful analytical outputs.","problem":"Working with a dataset can involve several disconnected steps. This project explores a more approachable workflow for moving from input data to reviewable analysis.","approach":["Provide a clear entry point for a CSV dataset.","Support data exploration and analytical processing.","Present outputs in a way that is easier to review."],"stack":["Python","CSV processing","Data analysis","Reporting"],"live":"https://muhammadrafique.pythonanywhere.com/","repo":"https://github.com/MuhammadRafiq215/Thor-Dataflow","color":"#7b91ff","evidence":"Live application and source repository links are available. Specific processing benchmarks are not asserted here."},
"Northstar Student Management":{
 "category":"EDTECH × APPLICATION ENGINEERING","title":"Bringing school workflows into one application.","summary":"A student management application designed to organise student information and support academic administration workflows.","problem":"School information and academic administration involve recurring records and workflows that benefit from a structured application.","approach":["Model the application around student and academic information.","Use a Python web application foundation.","Keep the administrative experience focused and understandable."],"stack":["Python","Flask","SQLAlchemy"],"live":"https://student-manaagement-system.streamlit.app/","repo":"https://github.com/MuhammadRafiq215?tab=repositories","color":"#29aa98","evidence":"The deployed application link is provided. The repository link currently opens the GitHub profile because a verified Northstar repository URL has not been confirmed."},
"FastAPI CSV Data Pipeline":{
 "category":"BACKEND × DATA","title":"Exploring structured data processing through an API.","summary":"An API-based CSV processing project tested with a dataset containing 38,964 rows and 22 columns.","problem":"Tabular datasets need predictable ways to enter a processing workflow and return structured results.","approach":["Use an API-oriented processing structure.","Work with CSV and tabular data.","Explore handling a dataset of 38,964 rows and 22 columns."],"stack":["Python","FastAPI","Pandas","REST API"],"live":None,"repo":"https://github.com/MuhammadRafiq215?tab=repositories","color":"#b28aff","evidence":"The dataset size is based on the project information supplied for this portfolio. No throughput or latency benchmark is claimed."}
}
selected=st.selectbox("CHOOSE A PROJECT STORY",list(stories.keys()))
p=stories[selected]
tags="".join(f'<span class="tag">{x}</span>' for x in p["stack"])
svg=f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 430"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{p["color"]}"/><stop offset="1" stop-color="#171d35"/></linearGradient></defs><rect width="1200" height="430" rx="30" fill="url(#g)"/><g stroke="#fff" stroke-opacity=".14"><path d="M0 107H1200M0 214H1200M0 321H1200M200 0V430M400 0V430M600 0V430M800 0V430M1000 0V430"/></g><circle cx="930" cy="135" r="185" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="3"/><circle cx="930" cy="135" r="125" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="2"/><rect x="72" y="74" width="300" height="280" rx="25" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".35"/><text x="115" y="240" fill="#fff" font-family="Arial" font-size="82" font-weight="700">MR.</text><text x="430" y="190" fill="#fff" font-family="Arial" font-size="36" font-weight="700">{p["category"]}</text><text x="430" y="245" fill="#fff" fill-opacity=".82" font-family="Arial" font-size="22">PROJECT STORY / CONCEPT VISUAL</text></svg>"""
art=base64.b64encode(svg.encode("utf-8")).decode("ascii")
st.markdown(f'<div class="story" style="border-top:5px solid {p["color"]}"><div class="kicker" style="color:#d7ef65">{p["category"]} / PROJECT STORY</div><h2>{selected}</h2><img class="story-cover" src="data:image/svg+xml;base64,{art}" alt="{selected} conceptual project artwork"><p style="font-size:18px;color:#fff">{p["title"]}</p><p>{p["summary"]}</p><div>{tags}</div></div>',unsafe_allow_html=True)
left,right=st.columns(2,gap="large")
with left:
 st.subheader("The problem space")
 st.write(p["problem"])
 st.subheader("Implementation direction")
 for i,item in enumerate(p["approach"],1): st.markdown(f"**{i:02d}** · {item}")
with right:
 st.subheader("Workflow map")
 flow="".join(f'<div style="padding:13px 16px;border-radius:12px;background:#fff;border:1px solid #e4e0d9;margin:7px 0;font-weight:700;color:#252b3b">{i+1:02d} &nbsp; {step}</div>' for i,step in enumerate(p["approach"]))
 st.markdown(flow,unsafe_allow_html=True)
 st.markdown('<div class="note"><b>Evidence & transparency</b><br>'+p["evidence"]+'</div>',unsafe_allow_html=True)
st.divider()
a,b=st.columns(2)
with a:
 if p["live"]: st.link_button("OPEN LIVE APPLICATION ↗",p["live"],use_container_width=True)
 else: st.info("No public live deployment is listed for this project.")
with b: st.link_button("OPEN SOURCE / PROJECT COLLECTION ↗",p["repo"],use_container_width=True)
if p["live"]:
 st.info("The hosting provider may block embedded previews. Use the direct launch button above for the most reliable experience.")
st.caption("Artwork on this page is original conceptual portfolio artwork, not a screenshot of the deployed product. Workflow maps are explanatory summaries, not verified internal architecture diagrams.")
