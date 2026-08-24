from pathlib import Path
import base64
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
PROFILE_PHOTO_CANDIDATES = [
  BASE_DIR / "assets" / "profile.jpg",
  BASE_DIR / "assets" / "profile.jpeg",
  BASE_DIR / "assets" / "profile.png",
  BASE_DIR / "assets" / "profile.webp",
]

st.set_page_config(
    page_title="Muhammad Rafique | AI & Data Science",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------
# Small inline icon system
# -----------------------------
ICONS = {
    "home": "⌂",
    "story": "↗",
    "education": "◈",
    "ai": "✦",
    "scholarship": "◎",
    "github": "◉",
    "instagram": "◎",
    "mail": "✉",
    "arrow": "→",
    "check": "✓",
}

def icon(name: str) -> str:
    return f'<span class="icon">{ICONS.get(name, "•")}</span>'

def photo_uri() -> str | None:
  for photo_path in PROFILE_PHOTO_CANDIDATES:
    if photo_path.exists():
      data = base64.b64encode(photo_path.read_bytes()).decode("utf-8")
      suffix = photo_path.suffix.lower().lstrip(".") or "jpeg"
      if suffix == "jpg":
        suffix = "jpeg"
      return f"data:image/{suffix};base64,{data}"
  return None

# -----------------------------
# Premium visual system
# -----------------------------
CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root{
  --paper:#f7f1e6;
  --paper-2:#fffaf0;
  --ink:#201a17;
  --muted:#665b52;
  --line:rgba(32,26,23,.13);
  --saffron:#d89220;
  --amber:#f1b84b;
  --terracotta:#a94e35;
  --olive:#6f7a43;
  --espresso:#2d2119;
  --cream:#fff8e9;
  --shadow:0 22px 60px rgba(72,48,20,.10);
}

*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0!important;
  background:
    radial-gradient(circle at 85% 8%, rgba(241,184,75,.18), transparent 28%),
    radial-gradient(circle at 8% 38%, rgba(169,78,53,.08), transparent 26%),
    var(--paper);
  color:var(--ink);
  font-family:"DM Sans",sans-serif;
}
a{color:inherit}
.icon{display:inline-flex;align-items:center;justify-content:center;width:1.25em;height:1.25em;font-weight:800}
.rafique-page{max-width:1180px;margin:0 auto;padding:0 26px 42px}
.nav-shell{
  position:sticky;top:10px;z-index:20;
  margin:10px auto 0;
  background:rgba(255,250,240,.92);
  border:1px solid var(--line);
  border-radius:22px;
  box-shadow:0 12px 34px rgba(72,48,20,.08);
  backdrop-filter:blur(16px);
}
.nav{
  min-height:70px;display:flex;align-items:center;gap:18px;
  padding:10px 14px 10px 18px;
}
.brand{display:flex;align-items:center;gap:11px;margin-right:auto;min-width:205px}
.brand-mark{
  width:42px;height:42px;border-radius:13px;
  display:grid;place-items:center;
  background:var(--espresso);color:#ffe5a5;
  font-family:"Manrope";font-weight:800;
}
.brand-name{font:800 15px "Manrope";letter-spacing:.02em}
.brand-sub{font-size:10px;color:var(--muted);letter-spacing:.13em;text-transform:uppercase}
.nav-links{display:flex;align-items:center;gap:4px;flex-wrap:wrap}
.nav-links a{
  text-decoration:none;padding:9px 10px;border-radius:11px;
  font-size:12px;font-weight:700;color:var(--muted);
}
.nav-links a:hover{background:#f1e4cf;color:var(--ink)}
.nav-cta{
  text-decoration:none;background:var(--saffron);color:#21170e;
  padding:11px 15px;border-radius:12px;font-weight:800;font-size:12px;
  white-space:nowrap;
}
.hero{
  min-height:700px;display:grid;grid-template-columns:1.05fr .95fr;
  align-items:center;gap:55px;padding:82px 0 64px;
}
.kicker{
  color:var(--terracotta);font:800 11px "Manrope";
  letter-spacing:.24em;text-transform:uppercase;
}
.hero h1{
  font:800 clamp(3.4rem,7.2vw,6.6rem)/.88 "Manrope";
  letter-spacing:-.075em;margin:18px 0 25px;
}
.hero h1 .gold{color:var(--saffron)}
.hero h1 .red{color:var(--terracotta)}
.lead{max-width:660px;color:var(--muted);font-size:17px;line-height:1.8}
.actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:27px}
.btn{
  display:inline-flex;align-items:center;gap:8px;
  text-decoration:none;padding:13px 17px;border-radius:13px;
  border:1px solid var(--line);font-weight:800;font-size:13px;
  transition:.18s ease;
}
.btn:hover{transform:translateY(-2px)}
.btn-primary{background:var(--espresso);color:#fff6e7;border-color:var(--espresso)}
.btn-gold{background:var(--saffron);color:#21170e;border-color:var(--saffron)}
.btn-light{background:var(--paper-2)}

.photo-card{
  position:relative;max-width:430px;margin:auto;
  background:linear-gradient(145deg,#3a2a1d,#a87528 70%,#d9a03c);
  border:10px solid #eee2ce;border-radius:34px;
  min-height:500px;overflow:hidden;box-shadow:var(--shadow);
}
.photo-card:before,.photo-card:after{
  content:"";position:absolute;border:1px solid rgba(255,239,185,.35);
  border-radius:50%;width:250px;height:250px;
}
.photo-card:before{right:-85px;top:55px}.photo-card:after{left:-130px;bottom:-95px}
.photo-card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.photo-placeholder{
  position:absolute;inset:0;display:flex;flex-direction:column;justify-content:flex-end;
  padding:34px;color:#fff0c8;
  background:radial-gradient(circle at 70% 20%,rgba(255,222,116,.28),transparent 20%);
}
.photo-placeholder .initials{font:800 86px "Manrope";letter-spacing:-.08em}
.photo-placeholder strong{font:800 13px "Manrope";letter-spacing:.18em}
.photo-placeholder span{margin-top:8px;font-size:11px;opacity:.8}

.mini-row{display:flex;gap:9px;flex-wrap:wrap;margin-top:25px}
.mini{
  border:1px solid var(--line);background:rgba(255,250,240,.75);
  border-radius:999px;padding:8px 11px;font-size:11px;font-weight:800;
}

.section{padding:76px 0;scroll-margin-top:100px}
.section-head{max-width:850px;margin-bottom:27px}
.section-no{font:800 10px "Manrope";letter-spacing:.24em;color:var(--terracotta);text-transform:uppercase}
.section h2{
  font:800 clamp(2.1rem,4.3vw,4.1rem)/.98 "Manrope";
  letter-spacing:-.055em;margin:10px 0 12px;
}
.section-intro{color:var(--muted);line-height:1.8;max-width:720px}
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.grid-3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{
  background:rgba(255,250,240,.78);border:1px solid var(--line);
  border-radius:24px;padding:24px;box-shadow:0 12px 38px rgba(72,48,20,.045);
}
.card.dark{background:var(--espresso);color:#fff4df;border-color:var(--espresso)}
.card h3{font:800 20px "Manrope";margin:0 0 9px}
.card p{color:var(--muted);line-height:1.75;font-size:14px}
.card.dark p{color:#dbcdb9}
.quote{
  font:700 25px/1.45 "Manrope";letter-spacing:-.03em;
  color:var(--espresso);
}
.tags{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.tag{
  padding:7px 10px;border-radius:999px;border:1px solid var(--line);
  font-size:11px;font-weight:800;background:#fffaf0;
}
.tag .icon{width:auto;height:auto;margin-right:4px;font-size:.95em}
.route{
  display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:22px;
}
.route-step{padding:22px;border-top:3px solid var(--saffron)}
.route-step:nth-child(2){border-color:var(--terracotta)}
.route-step:nth-child(3){border-color:var(--olive)}
.route-num{font:800 11px "Manrope";letter-spacing:.15em;color:var(--muted)}
.route-title{font:800 18px "Manrope";margin-top:8px}
.route-text{font-size:12px;color:var(--muted);margin-top:6px;line-height:1.6}

.grade{
  min-height:185px;display:flex;flex-direction:column;justify-content:space-between;
}
.grade-num{font:800 72px/.8 "Manrope";letter-spacing:-.08em}
.grade-label{color:var(--saffron);font:800 12px "Manrope";letter-spacing:.16em;text-transform:uppercase}
.grade small{color:var(--muted);font-size:11px}
.edu-meta{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:18px}
.edu-meta .card{min-height:155px}
.status{
  display:inline-block;margin-top:12px;padding:7px 10px;border-radius:999px;
  background:#f1dfb9;color:#6b4811;font-size:10px;font-weight:800;
}

.ai-track{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:22px}
.ai-step{position:relative;padding:18px;border-radius:19px;background:#fffaf0;border:1px solid var(--line)}
.ai-step:nth-child(2){background:#f6ead6}.ai-step:nth-child(3){background:#f3e1d8}.ai-step:nth-child(4){background:#e8ead7}.ai-step:nth-child(5){background:#ead9c3}
.ai-step strong{font:800 15px "Manrope"}
.ai-step p{font-size:11px;color:var(--muted);line-height:1.5;margin-bottom:0}

.scholarship-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:24px}
.scholarship{
  position:relative;overflow:hidden;min-height:340px;
  border-radius:28px;padding:25px;
  background:#fffaf0;border:1px solid var(--line);
  box-shadow:0 16px 44px rgba(72,48,20,.07);
}
.scholarship:after{
  content:"";position:absolute;right:-55px;top:-55px;width:160px;height:160px;
  border-radius:50%;background:rgba(216,146,32,.12);
}
.flag{font-size:38px}
.country{font:800 11px "Manrope";letter-spacing:.18em;text-transform:uppercase;color:var(--muted);margin-top:12px}
.scholarship h3{font:800 24px "Manrope";margin:8px 0}
.scholarship p{color:var(--muted);font-size:13px;line-height:1.7}
.reason-list{padding:0;margin:17px 0 0;list-style:none}
.reason-list li{font-size:12px;font-weight:700;padding:7px 0;border-bottom:1px dashed var(--line)}
.reason-list li:last-child{border-bottom:0}
.note{
  margin-top:18px;padding:15px 17px;border-radius:17px;
  background:#f2e4cc;border:1px solid var(--line);
  color:#5c4c3e;font-size:12px;line-height:1.65;
}

.connect{display:grid;grid-template-columns:1.2fr .8fr;gap:18px}
.socials{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.social{
  display:inline-flex;align-items:center;gap:8px;text-decoration:none;
  border-radius:13px;padding:12px 14px;border:1px solid var(--line);
  background:#fffaf0;font-weight:800;font-size:12px;
}
.social.primary{background:var(--espresso);color:#fff4df;border-color:var(--espresso)}
footer{padding:40px 0 15px;color:var(--muted);font-size:11px;text-align:center}

@media (max-width:950px){
  .nav-links{display:none}
  .hero{grid-template-columns:1fr;min-height:auto;padding-top:55px}
  .photo-card{min-height:430px}
  .grid-2,.connect{grid-template-columns:1fr}
  .grid-3,.scholarship-grid{grid-template-columns:1fr}
  .edu-meta{grid-template-columns:1fr}
  .ai-track{grid-template-columns:1fr}
  .route{grid-template-columns:1fr}
}
@media (max-width:600px){
  .rafique-page{padding:0 14px 30px}
  .brand{min-width:0}
  .brand-name{font-size:13px}
  .brand-sub{display:none}
  .nav-cta{display:none}
  .hero h1{font-size:3.3rem}
  .section{padding:54px 0}
  .photo-card{min-height:380px}
}
"""

def block(html: str):
    st.markdown(html, unsafe_allow_html=True)

st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

# -----------------------------
# Navigation
# -----------------------------
block(f"""
<div class="rafique-page">
  <div class="nav-shell">
    <nav class="nav">
      <div class="brand">
        <div class="brand-mark">MR</div>
        <div>
          <div class="brand-name">MUHAMMAD RAFIQUE</div>
          <div class="brand-sub">Rafiquee · AI · Data · Future</div>
        </div>
      </div>
      <div class="nav-links">
        <a href="#story">{icon("story")} Story</a>
        <a href="#education">{icon("education")} Education</a>
        <a href="#ai-data">{icon("ai")} AI & Data</a>
        <a href="#scholarships">{icon("scholarship")} Scholarships</a>
        <a href="#connect">{icon("mail")} Connect</a>
      </div>
      <a class="nav-cta" href="https://github.com/MuhammadRafiq215" target="_blank">GitHub {icon("arrow")}</a>
    </nav>
  </div>
""")

# -----------------------------
# Hero
# -----------------------------
photo = photo_uri()
if photo:
    photo_html = f'<img src="{photo}" alt="Muhammad Rafique profile photo">'
else:
    photo_html = """
    <div class="photo-placeholder">
      <div class="initials">MR</div>
      <strong>YOUR PROFILE PHOTO</strong>
      <span>Add your own photo as <b>assets/profile.jpg</b></span>
    </div>
    """

block(f"""
<section class="hero" id="home">
  <div>
    <div class="kicker">Pakistan · AI · Data · Future</div>
    <h1>From <span class="gold">South Waziristan</span><br>
        toward <span class="red">AI & Data.</span></h1>
    <p class="lead">
      I am Muhammad Rafique — an A-Level student from Pakistan, born in South Waziristan
      and currently studying in Karachi. Alongside formal education, I am building practical
      foundations in Artificial Intelligence and Data Science through Saylani / SMIT.
    </p>
    <div class="actions">
      <a class="btn btn-primary" href="#story">Explore My Story {icon("arrow")}</a>
      <a class="btn btn-gold" href="https://github.com/MuhammadRafiq215" target="_blank">{icon("github")} GitHub</a>
      <a class="btn btn-light" href="https://www.instagram.com/rafiqueuniverse98/" target="_blank">{icon("instagram")} Instagram</a>
    </div>
    <div class="mini-row">
      <span class="mini">O Levels · 1 A* · 4 As · 3 Bs</span>
      <span class="mini">A Levels · Mathematics + Computer Science</span>
      <span class="mini">CS Retake · November 2026</span>
    </div>
  </div>
  <div class="photo-card">{photo_html}</div>
</section>
""")

# -----------------------------
# Story
# -----------------------------
block(f"""
<section class="section" id="story">
  <div class="section-head">
    <div class="section-no">01 · The Journey</div>
    <h2>The journey didn't start in a laboratory.</h2>
    <p class="section-intro">It started in South Waziristan — with obstacles, uncertainty and a decision to keep learning anyway.</p>
  </div>
  <div class="grid-2">
    <article class="card dark">
      <div class="quote">“The circumstances around me did not decide how far I could learn.”</div>
      <p>
        Muhammad Rafique was born in South Waziristan. Despite facing many hurdles and
        difficult circumstances, he continued pursuing education. He completed O Levels
        as a private candidate, moved to Karachi for A Levels, and began learning AI and
        Data Science alongside formal education.
      </p>
      <div class="tags">
        <span class="tag">{icon("check")} Resilience</span><span class="tag">{icon("arrow")} Curiosity</span>
        <span class="tag">{icon("ai")} Self-learning</span><span class="tag">{icon("scholarship")} Global ambition</span>
      </div>
    </article>
    <article class="card">
      <h3>From one place to a wider world.</h3>
      <p>
        The goal is not simply to leave home. It is to gain access to strong education,
        research, technology and international academic environments — and eventually
        use those opportunities to create useful work and contribute to Pakistan.
      </p>
      <div class="route">
        <div class="route-step"><div class="route-num">01</div><div class="route-title">South Waziristan</div><div class="route-text">Origin and beginning.</div></div>
        <div class="route-step"><div class="route-num">02</div><div class="route-title">Karachi</div><div class="route-text">Current A-Level study base.</div></div>
        <div class="route-step"><div class="route-num">03</div><div class="route-title">The World</div><div class="route-text">AI, research and global education.</div></div>
      </div>
    </article>
  </div>
</section>
""")

# -----------------------------
# Education
# -----------------------------
block("""
<section class="section" id="education">
  <div class="section-head">
    <div class="section-no">02 · Education</div>
    <h2>Learning while building.</h2>
    <p class="section-intro">Formal Cambridge education combined with practical technology learning and a clear international direction.</p>
  </div>
  <div class="grid-3">
    <article class="card grade"><div class="grade-num">1</div><div><div class="grade-label">A*</div><small>O Level result</small></div></article>
    <article class="card grade dark"><div class="grade-num">4</div><div><div class="grade-label">A</div><small>O Level results</small></div></article>
    <article class="card grade"><div class="grade-num">3</div><div><div class="grade-label">B</div><small>O Level results</small></div></article>
  </div>
  <div class="edu-meta">
    <article class="card"><h3>A Levels</h3><p>Currently studying Mathematics and Computer Science in Karachi, Pakistan.</p><span class="status">Computer Science retake · November 2026</span></article>
    <article class="card"><h3>The Professionals Core Academy</h3><p>Current A-Level study base in Karachi, Pakistan.</p></article>
    <article class="card"><h3>Saylani / SMIT</h3><p>Artificial Intelligence & Data Science learning alongside formal education.</p></article>
  </div>
</section>
""")

# -----------------------------
# AI & Data
# -----------------------------
block("""
<section class="section" id="ai-data">
  <div class="section-head">
    <div class="section-no">03 · Beyond the Syllabus</div>
    <h2>Learning AI by building foundations.</h2>
    <p class="section-intro">The long-term direction is Artificial Intelligence, Data Science, software development and eventually research.</p>
  </div>
  <div class="card">
    <h3>A practical learning path</h3>
    <div class="ai-track">
      <div class="ai-step"><strong>Python</strong><p>Programming foundation.</p></div>
      <div class="ai-step"><strong>Data</strong><p>Analysis and insight.</p></div>
      <div class="ai-step"><strong>Machine Learning</strong><p>Pattern-aware systems.</p></div>
      <div class="ai-step"><strong>AI</strong><p>Intelligent applications.</p></div>
      <div class="ai-step"><strong>Software</strong><p>Turning ideas into useful tools.</p></div>
    </div>
    <div class="tags">
      <span class="tag">Python</span><span class="tag">Data Analysis</span><span class="tag">Machine Learning</span>
      <span class="tag">Artificial Intelligence</span><span class="tag">Software Development</span>
      <span class="tag">Independent Learning</span>
    </div>
  </div>
</section>
""")

# -----------------------------
# Scholarships
# -----------------------------
block("""
<section class="section" id="scholarships">
<div class="section-head">
  <div class="section-no">04 · Global Education</div>
  <h2>The world is the next classroom.</h2>
  <p class="section-intro">
    These are scholarship pathways Muhammad Rafique is interested in exploring. They are
    aspirations, not claims of acceptance or eligibility.
  </p>
</div>

<div class="scholarship-grid">
  <article class="scholarship">
    <div class="flag">🇹🇷</div><div class="country">Türkiye</div>
    <h3>Türkiye Bursları</h3>
    <p>One of the strongest matches because fully funded undergraduate routes can support tuition, accommodation, stipend, health insurance and travel, subject to the specific cycle and eligibility.</p>
    <ul class="reason-list">
      <li>✓ Strong fit for AI / CS / engineering</li>
      <li>✓ Financial accessibility matters</li>
      <li>✓ Major international study opportunity</li>
    </ul>
  </article>
  <article class="scholarship">
    <div class="flag">🇷🇴</div><div class="country">Romania</div>
    <h3>Romanian Government Scholarships</h3>
    <p>Interesting because European academic exposure and scholarship pathways may reduce financial barriers while opening a new study environment.</p>
    <ul class="reason-list">
      <li>✓ European academic exposure</li>
      <li>✓ STEM opportunities worth monitoring</li>
      <li>✓ Alternative route for undergraduate study</li>
    </ul>
  </article>
  <article class="scholarship">
    <div class="flag">🇨🇳</div><div class="country">China</div>
    <h3>Chinese Government Scholarship</h3>
    <p>Relevant because China has a major technology, engineering and AI ecosystem and multiple scholarship pathways for international students.</p>
    <ul class="reason-list">
      <li>✓ Strong AI / computing ecosystem</li>
      <li>✓ Research and technology exposure</li>
      <li>✓ Multiple universities and pathways</li>
    </ul>
  </article>
</div>
<div class="note">
  <b>Important:</b> Scholarship policies, benefits, deadlines and eligibility can change.
  The website intentionally describes these as pathways under consideration rather than
  guaranteed opportunities.
</div>
</section>
""")

# -----------------------------
# Connect
# -----------------------------
block(f"""
<section class="section" id="connect">
  <div class="section-head">
    <div class="section-no">05 · Connect</div>
    <h2>The next chapter is still being written.</h2>
    <p class="section-intro">Follow the journey, explore the work, or connect directly.</p>
  </div>
  <div class="connect">
    <article class="card dark">
      <h3>Find Muhammad Rafique online.</h3>
      <p>GitHub is the main technical profile. Instagram is the personal/social profile.</p>
      <div class="socials">
        <a class="social primary" href="https://github.com/MuhammadRafiq215" target="_blank">{icon("github")} GitHub</a>
        <a class="social" href="https://www.instagram.com/rafiqueuniverse98/" target="_blank">{icon("instagram")} Instagram</a>
        <a class="social" href="mailto:muhammadrafiqcoder@gmail.com">{icon("mail")} Email</a>
      </div>
    </article>
    <article class="card">
      <h3>Current identity</h3>
      <div class="tags">
        <span class="tag">Pakistan</span><span class="tag">A-Level Student</span>
        <span class="tag">AI</span><span class="tag">Data Science</span>
        <span class="tag">Global Education</span>
      </div>
      <p style="margin-top:20px">Muhammad Rafique · Rafiquee</p>
    </article>
  </div>
</section>
<footer>
  Muhammad Rafique · Rafiquee · AI · Data · Education · Future
</footer>
</div>
""")
