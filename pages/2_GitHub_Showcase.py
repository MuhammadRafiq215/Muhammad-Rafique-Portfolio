import streamlit as st

st.set_page_config(initial_sidebar_state="expanded",page_title="GitHub Showcase | Muhammad Rafique", page_icon="⌘", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700&family=Manrope:wght@600;700;800&display=swap');
.stApp{background:radial-gradient(ellipse at 80% 0%,rgba(241,199,122,.09),transparent 30%),#0b1110;color:#f3f6ef;font-family:'DM Sans',sans-serif}
.block-container{max-width:1100px;padding-top:2rem}
h1,h2,h3{font-family:Manrope,sans-serif;color:#f3f6ef}\n[data-testid="stSidebar"]{background:linear-gradient(180deg,#111d19,#0c1412);border-right:1px solid rgba(179,220,198,.15)}\n[data-testid="stSidebar"] a{color:#c3d9cb!important;text-decoration:none!important}
p{color:#aab9ae;line-height:1.75}
.kicker{color:#73e0b2;font-size:10px;font-weight:800;letter-spacing:.2em;text-transform:uppercase}
.panel{padding:22px;border:1px solid rgba(179,220,198,.15);border-radius:20px;background:linear-gradient(145deg,#192a22,#0f1915);height:100%}
a{color:#f1c77a}
</style>
""",unsafe_allow_html=True)
with st.sidebar:
    st.markdown('<div style="font:800 21px Manrope;color:#f3f6ef">MR<span style="color:#73e0b2">.</span></div><div style="font-size:9px;letter-spacing:.2em;color:#9db6a5;margin:2px 0 18px">PORTFOLIO / NAVIGATION</div>',unsafe_allow_html=True)
    st.page_link("main.py",label="⌂ Portfolio Home")
    st.page_link("pages/1_Project_Lab.py",label="✦ Project Lab")\n    st.page_link("pages/2_GitHub_Showcase.py",label="⌘ GitHub Showcase")
    st.markdown("---")
    st.markdown('<a href="https://github.com/MuhammadRafiq215" target="_blank">GitHub ↗</a><br><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LinkedIn ↗</a>',unsafe_allow_html=True)

PROFILE="https://github.com/MuhammadRafiq215"
REPOS=PROFILE+"?tab=repositories"
st.markdown('<div class="kicker">Portfolio / Open-source workspace</div>',unsafe_allow_html=True)
st.title("GitHub Showcase")
st.write("Explore the code behind the projects, browse repositories and follow ongoing development.")
left,right=st.columns([1.2,.8],gap="large")
with left:
    st.markdown('<div class="panel"><h3>MuhammadRafiq215</h3><p>Python · AI and data projects · application development · learning through building</p><p>Use the repository explorer to review source code, project documentation and commit history.</p></div>',unsafe_allow_html=True)
    st.link_button("Open GitHub profile",PROFILE)
    st.link_button("Browse all repositories",REPOS)
with right:
    st.markdown('<div class="panel"><div class="kicker">Professional network</div><h3>Connect beyond code</h3><p>Follow project updates, learning milestones and professional activity.</p></div>',unsafe_allow_html=True)
    st.link_button("Open LinkedIn profile","https://www.linkedin.com/in/muhammad-rafique-ai")
st.subheader("Featured live builds")
cards=[
("EduBridge AI","AI-powered education platform","https://educationbridge-ai.streamlit.app/"),
("Thor-Dataflow","Data workflow and analytics application","https://muhammadrafique.pythonanywhere.com/"),
("Student Management System","Student information management application","https://student-manaagement-system.streamlit.app/")
]
cols=st.columns(3,gap="medium")
for col,(name,desc,url) in zip(cols,cards):
    with col:
        st.markdown(f'<div class="panel"><h3>{name}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
        st.link_button("Open live project",url)
st.subheader("Find work by topic")
topic=st.selectbox("Choose a GitHub search topic",["AI and machine learning","Data analysis and pipelines","Python web applications","All repositories"])
queries={
"AI and machine learning":"AI machine learning",
"Data analysis and pipelines":"data analysis pipeline",
"Python web applications":"Python Streamlit Flask",
"All repositories":""
}
query=queries[topic]
search_url=REPOS if not query else "https://github.com/MuhammadRafiq215?tab=repositories&q="+query.replace(" ","+")
st.link_button("Explore matching repositories on GitHub",search_url)
st.caption("Repository listings and live activity are opened directly on GitHub so the information remains current. This page does not invent contribution counts, stars or repository statistics.")
