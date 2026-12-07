from pathlib import Path
import base64
import streamlit as st

st.set_page_config(
    page_title="Muhammad Rafique | AI, Data & Software",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).resolve().parent
ART = ROOT / "assets" / "hero.svg"
GITHUB = "https://github.com/MuhammadRafiq215"
LINKEDIN = "https://www.linkedin.com/in/muhammad-rafique-ai"
EMAIL = "mailto:muhammadrafiqcoder@gmail.com"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root{
 --paper:#f6f3eb;--white:#fffefa;--ink:#171923;--muted:#626675;--line:#e6e1d7;
 --orange:#ff5b35;--blue:#3e57f4;--lime:#d7f45b;--violet:#9b69f7;--aqua:#4bdac8;--pink:#ff83ad;
}
.stApp{background:var(--paper);color:var(--ink);font-family:'DM Sans',sans-serif}
header[data-testid="stHeader"]{background:rgba(246,243,235,.86)}
#MainMenu,footer{visibility:hidden}
.block-container{max-width:1280px;padding-top:1rem;padding-bottom:4rem}
h1,h2,h3{font-family:'Space Grotesk',sans-serif;color:var(--ink);letter-spacing:-.055em}
p{color:var(--muted);line-height:1.75}
[data-testid="stSidebar"]{background:#171d32;border-right:1px solid #2b3452}
[data-testid="stSidebar"]>div{padding-top:1.5rem}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{font-size:12px;color:#c2c8d8}
[data-testid="stSidebar"] a{color:#f7f4ec!important;text-decoration:none!important;font-weight:700}
[data-testid="stSidebar"] a:hover{color:var(--lime)!important}
[data-testid="stSidebar"] [data-testid="stPageLink"] a{border:1px solid #3c4667;border-radius:12px;padding:9px 12px;background:#202943}
.topbar{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:14px 18px;border:1px solid #e6e1d7;border-radius:16px;background:rgba(255,254,250,.9);margin-bottom:18px;box-shadow:0 8px 28px rgba(38,34,24,.045)}
.brand{font:700 15px 'Space Grotesk';letter-spacing:-.03em;color:#171923}.brand span{color:var(--orange)}
.navlinks{display:flex;gap:19px;flex-wrap:wrap}.navlinks a{font-size:10px;text-decoration:none;color:#5d6070;font-weight:800;letter-spacing:.08em}.navlinks a:hover{color:var(--orange)}
.eyebrow,.kicker{font:500 10px 'DM Mono',monospace;letter-spacing:.15em;text-transform:uppercase;color:#4b536b}
.hero{padding:35px 0 27px;animation:rise .75s cubic-bezier(.2,.75,.2,1) both}
.hero h1{font-size:clamp(3.5rem,7.4vw,6.8rem);line-height:.91;letter-spacing:-.085em;margin:17px 0 22px}
.hero .line-two{color:var(--orange)}
.lead{font-size:16px;max-width:650px;color:#505361;line-height:1.85}
.hero-label{display:inline-flex;align-items:center;gap:9px;border:1px solid #e6e1d7;background:#fffefa;border-radius:999px;padding:8px 12px;font:500 10px 'DM Mono';color:#525667}
.live-dot{width:7px;height:7px;border-radius:50%;background:#35b98b;box-shadow:0 0 0 4px rgba(53,185,139,.14);animation:pulse 2s infinite}
.pills,.tags{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0}
.pill,.tag{padding:7px 11px;border-radius:999px;border:1px solid #dedbd1;background:#fffefa;font-size:10px;font-weight:700;color:#424654}
.btn{display:inline-block;text-decoration:none!important;padding:12px 16px;border-radius:10px;border:1px solid #d9d5ca;background:#fffefa;color:#222638!important;font-size:12px;font-weight:800;margin:3px 6px 3px 0;transition:transform .22s,box-shadow .22s,background .22s}
.btn.primary{background:var(--orange);color:white!important;border-color:var(--orange);box-shadow:0 7px 0 #d94325}
.btn:hover{transform:translateY(-3px);box-shadow:0 9px 20px rgba(31,31,42,.12)}
.hero-art{position:relative;border-radius:26px;overflow:hidden;background:#e9e5dc;border:1px solid #ddd7ca;box-shadow:0 20px 45px rgba(43,37,26,.1);animation:artFloat 7s ease-in-out infinite}
.hero-art img{display:block;width:100%;height:auto;min-height:400px;object-fit:cover}
.art-sticker{position:absolute;z-index:2;padding:10px 13px;border-radius:12px;font:700 10px 'DM Mono';box-shadow:0 8px 20px rgba(20,20,30,.12);animation:sticker 5s ease-in-out infinite}
.art-sticker.one{left:5%;top:8%;background:var(--lime);color:#1d2430;transform:rotate(-5deg)}
.art-sticker.two{right:5%;bottom:10%;background:var(--blue);color:white;transform:rotate(4deg);animation-delay:-2s}
.section{padding:54px 0 12px;scroll-margin-top:22px}
.section-kicker{font:500 10px 'DM Mono',monospace;letter-spacing:.15em;color:var(--orange);text-transform:uppercase}
.section-title{font:700 clamp(2.2rem,4.5vw,3.7rem)/1.02 'Space Grotesk';letter-spacing:-.065em;margin:10px 0;color:var(--ink)}
.section-desc{max-width:720px;color:#666978;margin-bottom:24px}
.panel,.project,.skill,.cert,.edu{height:100%;padding:23px;border:1px solid #e5e0d6;border-radius:19px;background:var(--white);box-shadow:0 8px 28px rgba(35,32,24,.045)}
.panel h3,.project h3,.skill h3,.cert h3,.edu h3{font-size:18px;margin:0 0 10px;color:#1b1d29}
.panel p,.project p,.skill p,.cert p,.edu p{font-size:12px;margin:0;color:#656978}
.panel.accent-orange{border-top:5px solid var(--orange)}.panel.accent-blue{border-top:5px solid var(--blue)}.panel.accent-lime{border-top:5px solid #b4d82d}
.project{display:flex;flex-direction:column;gap:11px;min-height:300px;position:relative;overflow:hidden;transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s,border-color .25s}
.project:hover{transform:translateY(-7px) rotate(-.35deg);box-shadow:0 18px 35px rgba(37,34,27,.12);border-color:#c9c2b3}
.project:after{content:'';position:absolute;width:100px;height:100px;border-radius:50%;right:-45px;top:-48px;background:var(--accent);opacity:.13;transition:transform .35s}
.project:hover:after{transform:scale(1.8)}
.project .type{font:500 9px 'DM Mono';letter-spacing:.13em;text-transform:uppercase;color:var(--accent);font-weight:700}
.project .tags{margin:0}.tag{font-size:9px;padding:5px 8px;background:#f7f5ef}
.project a{font-size:11px;color:var(--accent);font-weight:800;text-decoration:none;margin-top:auto}
.project-icon{height:86px;border-radius:14px;background:var(--accent);display:flex;align-items:center;justify-content:center;font:700 26px 'Space Grotesk';color:white;letter-spacing:-.08em;position:relative;overflow:hidden}
.project-icon:after{content:'';position:absolute;width:115px;height:115px;border:1px solid rgba(255,255,255,.4);border-radius:50%;right:-28px;top:-48px;box-shadow:0 0 0 13px rgba(255,255,255,.08),0 0 0 27px rgba(255,255,255,.06)}
.project-icon span{position:relative;z-index:1}
.skill{padding:18px;min-height:125px;border-top:4px solid var(--accent);transition:transform .2s}
.skill:hover{transform:translateY(-4px)}.skill h3{font-size:14px}.skill p{font-size:11px}
.timeline{border-left:2px solid #e7e1d6;padding-left:20px;margin-top:18px}
.event{position:relative;padding:0 0 22px}.event:before{content:'';position:absolute;left:-26px;top:4px;width:10px;height:10px;border-radius:50%;background:var(--event);box-shadow:0 0 0 4px #f6f3eb}
.event strong{font-size:13px;color:#202331;display:block}.event span{font:500 10px 'DM Mono';color:#777b88}.event p{font-size:11px;margin:5px 0 0}
.edu{border-top:5px solid var(--accent)}.edu strong{font:700 16px 'Space Grotesk';color:#202331}.edu p{font-size:11px;margin:7px 0 0}
.cert{padding:19px;min-height:145px;border-top:4px solid var(--accent)}
.cert-mark{font:500 10px 'DM Mono';letter-spacing:.12em;color:#6c7180;margin-bottom:16px}
.contact{padding:34px;border-radius:23px;background:#202943;color:white;position:relative;overflow:hidden}
.contact:after{content:'✳';position:absolute;right:4%;top:-35px;font-size:190px;color:rgba(215,244,91,.13);animation:slowSpin 22s linear infinite}
.contact h2{font:700 clamp(2rem,4vw,3rem) 'Space Grotesk';color:white;letter-spacing:-.06em}
.contact p{color:#c9cede;max-width:650px}
.contact .eyebrow{color:var(--lime)}
.footer{border-top:1px solid #e4dfd4;margin-top:55px;padding-top:20px;text-align:center;font:500 10px 'DM Mono';color:#858795}
.arch{display:flex;align-items:center;justify-content:center;gap:9px;flex-wrap:wrap;padding:19px;border:1px solid #e5e0d6;border-radius:16px;background:#fffefa}
.arch span{padding:10px 13px;border-radius:9px;background:#f2f0e8;border:1px solid #e5e0d6;font-size:10px;font-weight:800;color:#323748}.arch b{color:var(--orange);font-size:16px}
.marquee{overflow:hidden;border-top:1px solid #e3ded3;border-bottom:1px solid #e3ded3;padding:13px 0;margin:12px 0 4px;background:#f0ede4}
.marquee-track{display:flex;gap:34px;white-space:nowrap;width:max-content;animation:marquee 28s linear infinite}
.marquee span{font:500 10px 'DM Mono';letter-spacing:.14em;color:#4b5060;text-transform:uppercase}
.marquee i{font-style:normal;color:var(--orange);padding-left:34px}
div[data-testid="stSelectbox"] label,div[data-testid="stTextInput"] label{color:#4b5060;font-size:11px;font-weight:800}
div[data-testid="stSelectbox"]>div>div{background:#fffefa;border-color:#d9d4c8;color:#222638}
div[data-testid="stTextInput"] input{background:#fffefa;color:#222638;border:1px solid #d9d4c8}
div[data-testid="stExpander"]{border:1px solid #e3ded3;border-radius:14px;background:#fffefa}
[data-testid="stMetric"]{background:#fffefa;border:1px solid #e5e0d6;padding:16px;border-radius:15px;box-shadow:0 6px 18px rgba(35,32,24,.035)}
[data-testid="stMetricLabel"]{color:#666978}[data-testid="stMetricValue"]{color:#202331;font-family:'Space Grotesk'}
[data-testid="stButton"] button{background:var(--orange);color:white;border:0;border-radius:10px;font-weight:800}
@keyframes rise{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:translateY(0)}}
@keyframes artFloat{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-7px) rotate(.3deg)}}
@keyframes sticker{0%,100%{translate:0 0}50%{translate:0 -8px}}
@keyframes pulse{0%,100%{box-shadow:0 0 0 4px rgba(53,185,139,.14)}50%{box-shadow:0 0 0 7px rgba(53,185,139,.04)}}
@keyframes slowSpin{to{transform:rotate(360deg)}}
@keyframes marquee{to{transform:translateX(-50%)}}
@media(max-width:760px){.navlinks{display:none}.hero{padding:18px 0 28px}.hero h1{font-size:3.4rem}.lead{font-size:14px}.hero-art img{min-height:260px}.topbar{margin-bottom:12px}.section{padding-top:40px}.project{min-height:250px}.contact{padding:24px}}

/* Stronger colour visibility and layered surfaces */
:root{--paper:#eee9dc;--white:#fff8e9;--ink:#171923;--muted:#454b5a;--line:#d9d1c3;--orange:#f34f2e;--blue:#2949e8;--lime:#d5f052;--violet:#8650e8;--aqua:#18a997;--pink:#ed5f98}
.stApp{background:linear-gradient(135deg,#f2eee3 0%,#f7eadf 38%,#e9efff 72%,#f0e7fa 100%)!important;color:#171923!important}
p{color:#454b5a!important}
.lead{color:#353b49!important}
.section-desc{color:#454b5a!important}
.panel{background:linear-gradient(135deg,#fff5d9 0%,#ffebe1 100%)!important;border-color:#e0cfc0!important}
.panel.accent-blue{background:linear-gradient(135deg,#e5edff,#e8e3ff)!important}
.panel.accent-lime{background:linear-gradient(135deg,#eff6d8,#dcf3e9)!important}
.project{background:linear-gradient(145deg,#fff4d8 0%,#ffe7e0 52%,#eee6ff 100%)!important;border-color:#dfd0c5!important}
.project:nth-of-type(2n){background:linear-gradient(145deg,#e2edff 0%,#e8e2ff 52%,#fce5ef 100%)!important}
.project .tag{background:rgba(255,255,255,.82)!important;border-color:#d8cfc5!important;color:#293044!important}
.project-icon{box-shadow:inset 0 0 0 1px rgba(255,255,255,.22),0 8px 18px rgba(28,35,62,.13)}
.project-icon span{filter:drop-shadow(0 2px 2px rgba(0,0,0,.12))}
.skill{background:linear-gradient(145deg,#fff4d8,#e5f2ff 65%,#f0e6ff)!important;border-color:#d8d4d2!important}
.cert{background:linear-gradient(145deg,#fff5df,#ffe8ef)!important;border-color:#e2d2ca!important}
.edu{background:linear-gradient(145deg,#e7efff,#f0e7ff)!important;border-color:#d5d0e3!important}
.hero-label,.pill{background:#fff9e9!important;border-color:#cfc5b5!important;color:#293044!important}
.btn.primary{background:linear-gradient(100deg,#f34f2e,#f47a3c)!important;border-color:#d94429!important;color:#fff!important}
.btn:not(.primary){background:#fff8e9!important;color:#202638!important;border-color:#cfc5b5!important}
.contact{background:linear-gradient(115deg,#1d2948 0%,#3b2c61 55%,#244c5b 100%)!important;border:1px solid #59678c}
.marquee{background:linear-gradient(90deg,#d9f052,#ffb98b 45%,#a8e8df 100%)!important;border-color:#c9c3b5!important}
.marquee span{color:#202638!important;font-weight:700}
[data-testid="stMetric"]{background:linear-gradient(140deg,#fff4d9,#e8edff)!important;border-color:#d6ccbd!important}
[data-testid="stMetricLabel"]{color:#414758!important}[data-testid="stMetricValue"]{color:#171923!important}
[data-testid="stSelectbox"] label,[data-testid="stTextInput"] label{color:#343b4d!important}
[data-testid="stSelectbox"]>div>div,[data-testid="stTextInput"] input{background:#fff9ec!important;color:#202638!important;border-color:#bdb5a8!important}

/* High-contrast, colourful portfolio navigation */
[data-testid="stSidebar"]{
 background:linear-gradient(165deg,#18213d 0%,#202b4b 48%,#30234d 100%)!important;
 border-right:1px solid #475477!important;
 box-shadow:12px 0 40px rgba(20,25,45,.10);
}
[data-testid="stSidebar"]>div{padding:1.1rem .85rem 1.3rem}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#d5dced!important}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] strong{color:#f6f4ec!important;letter-spacing:.12em;font:700 9px 'DM Mono',monospace}
[data-testid="stSidebar"] a{color:#f8f5ec!important;text-decoration:none!important;font-weight:700!important}
[data-testid="stSidebar"] a:hover{color:#d7f45b!important}
[data-testid="stSidebar"] [data-testid="stPageLink"] a{
 display:flex;align-items:center;gap:9px;background:linear-gradient(110deg,#303c60,#273451)!important;
 border:1px solid #566487!important;border-radius:12px!important;padding:11px 13px!important;
 color:#fff!important;transition:transform .2s,background .2s,border-color .2s,box-shadow .2s;
 box-shadow:0 4px 12px rgba(0,0,0,.12)
}
[data-testid="stSidebar"] [data-testid="stPageLink"] a:hover{
 transform:translateX(4px);background:linear-gradient(100deg,#ff6846,#ef4e39)!important;
 border-color:#ff967e!important;box-shadow:0 7px 18px rgba(255,91,53,.22);color:#fff!important
}
[data-testid="stSidebar"] hr{border-color:#485477!important;margin:14px 0!important}
.sidebar-brand{display:flex;align-items:center;justify-content:space-between;padding:8px 4px 17px}
.sidebar-monogram{font:700 25px 'Space Grotesk';letter-spacing:-.08em;color:#fff}
.sidebar-monogram span{color:#ff744e}
.sidebar-edition{font:500 8px 'DM Mono';letter-spacing:.15em;color:#b7c2dc}
.sidebar-profile{padding:15px;border:1px solid #536184;border-radius:17px;background:linear-gradient(145deg,#344366,#272f50 70%,#3c2d58);box-shadow:0 12px 26px rgba(0,0,0,.16);margin:0 0 18px}
.sidebar-avatar{width:42px;height:42px;border-radius:13px;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#ff744e,#ffbd68 48%,#d7f45b);color:#202943;font:700 17px 'Space Grotesk';box-shadow:0 5px 16px rgba(255,116,78,.25)}
.sidebar-name{font:700 14px 'Space Grotesk';color:#fff;margin-top:12px}
.sidebar-role{font:500 10px 'DM Sans';color:#d1d8e8;margin-top:4px;line-height:1.5}
.sidebar-status{display:inline-flex;align-items:center;gap:7px;margin-top:12px;padding:6px 9px;border-radius:999px;background:#263f49;color:#bdf5d8;font:500 8px 'DM Mono';letter-spacing:.08em}
.sidebar-status:before{content:'';width:6px;height:6px;border-radius:50%;background:#5ee0a5;box-shadow:0 0 0 4px rgba(94,224,165,.12)}
.sidebar-section-label{font:500 9px 'DM Mono';letter-spacing:.16em;color:#aebbd8;margin:18px 4px 9px}
.sidebar-anchor{display:flex;align-items:center;gap:10px;padding:9px 11px;margin:4px 0;border-radius:10px;color:#e8edf8!important;font:600 11px 'DM Sans';transition:all .2s;border:1px solid transparent}
.sidebar-anchor .nav-icon{width:22px;height:22px;border-radius:7px;display:inline-flex;align-items:center;justify-content:center;background:#3a4667;color:#d7f45b;font-size:11px}
.sidebar-anchor:hover{background:#344263;border-color:#5c6b90;transform:translateX(3px)}
.sidebar-socials{display:flex;gap:7px;flex-wrap:wrap;margin:5px 0 12px}
.sidebar-socials a{padding:8px 10px;border:1px solid #536184;border-radius:9px;background:#263451;font:700 9px 'DM Mono';color:#edf1fa!important;transition:all .2s}
.sidebar-socials a:hover{background:#d7f45b;color:#1c243a!important;border-color:#d7f45b;transform:translateY(-2px)}
.sidebar-bottom-label{font:500 9px 'DM Mono';letter-spacing:.16em;color:#ffb69f;margin:10px 4px 9px}
.sidebar-bottom-note{font:400 9px 'DM Sans';color:#aebbd8;margin:0 4px 8px}

.topbar{background:linear-gradient(100deg,#fff9eb,#f8e9df 55%,#e9edff)!important;border-color:#d9d0c2!important}
.art-sticker.one{background:#d5f052!important;color:#202638!important}
.art-sticker.two{background:#2949e8!important;color:#fff!important}
.project{transform-style:preserve-3d}
.project:before{content:'';position:absolute;inset:-1px;z-index:0;pointer-events:none;background:linear-gradient(110deg,transparent 20%,rgba(255,255,255,.7) 45%,transparent 68%);transform:translateX(-130%);transition:transform .7s ease}
.project:hover:before{transform:translateX(130%)}
.project:hover .project-icon{transform:translateY(-3px) rotate(-2deg) scale(1.025);filter:saturate(1.2)}
.project-icon{transition:transform .3s cubic-bezier(.2,.8,.2,1),filter .3s}
.skill:hover{box-shadow:0 14px 30px rgba(39,49,86,.14);border-color:#a9b8e4}
.btn:focus-visible,a:focus-visible,button:focus-visible{outline:3px solid #f34f2e!important;outline-offset:3px!important}
@keyframes colourPulse{0%,100%{filter:saturate(1)}50%{filter:saturate(1.35)}}
@keyframes revealUp{from{opacity:0;transform:translateY(32px)}to{opacity:1;transform:translateY(0)}}
@keyframes softGlow{0%,100%{box-shadow:0 0 0 0 rgba(243,79,46,0)}50%{box-shadow:0 0 0 7px rgba(243,79,46,.10)}}
.hero-label{animation:softGlow 3.8s ease-in-out infinite}
.section-title{animation:revealUp .7s both}
@supports (animation-timeline:view()){.section-title{animation:revealUp linear both;animation-timeline:view();animation-range:entry 0% entry 42%}}
@media(max-width:760px){.stApp{background:linear-gradient(160deg,#f2eee3,#f9e8df 50%,#e8edff)!important}.project{min-height:265px}.sidebar-profile{padding:12px}}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}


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

"""
st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="sidebar-brand"><div class="sidebar-monogram">MR<span>.</span></div><div class="sidebar-edition">PORTFOLIO / 2026</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-profile"><div class="sidebar-avatar">MR</div><div class="sidebar-name">Muhammad Rafique</div><div class="sidebar-role">A-Level Student · AI & Data Science<br>Python · Software Builder</div><div class="sidebar-status">BUILDING & LEARNING</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-section-label">EXPLORE THIS PAGE</div>', unsafe_allow_html=True)
    for icon, label, anchor in [("⌂","Overview","#top"),("✳","About","#about"),("▦","Projects","#projects"),("⌘","Skills","#skills"),("◷","Experience","#experience"),("▤","Education","#education"),("✦","Current direction","#now"),("✉","Contact","#contact")]:
        st.markdown(f'<a class="sidebar-anchor" href="{anchor}"><span class="nav-icon">{icon}</span>{label}</a>', unsafe_allow_html=True)
    st.markdown('<hr><div class="sidebar-bottom-label">PORTFOLIO PAGES</div><div class="sidebar-bottom-note">Jump between the main sections of my work.</div>', unsafe_allow_html=True)
    st.page_link(ROOT / "main.py", label="⌂  Main")
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✳  Project Lab")
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘  GitHub Showcase")
    st.markdown('<div class="sidebar-section-label">CONNECT</div><div class="sidebar-socials"><a href="https://github.com/MuhammadRafiq215" target="_blank">GITHUB ↗</a><a href="https://www.linkedin.com/in/muhammad-rafique-ai" target="_blank">LINKEDIN ↗</a><a href="mailto:muhammadrafiqcoder@gmail.com">EMAIL ↗</a></div>', unsafe_allow_html=True)

st.markdown('<meta name="description" content="Muhammad Rafique — A-Level student exploring AI, Data Science and software engineering."><meta name="theme-color" content="#f6f3eb">', unsafe_allow_html=True)

def heading(number, title, description):
    st.markdown(f'<div class="section"><div class="section-kicker">{number}</div><div class="section-title">{title}</div><div class="section-desc">{description}</div></div>', unsafe_allow_html=True)

def project_card(item, index):
    title, kind, description, tech, url, mark = item
    palette = ["#ff5b35","#3e57f4","#8052dc","#159b8d","#c18b14","#db5684"]
    accent = palette[index % len(palette)]
    tags = "".join(f'<span class="tag">{tag}</span>' for tag in tech)
    link = f'<a href="{url}" target="_blank" rel="noopener">Open live project ↗</a>' if url else f'<a href="{GITHUB}?tab=repositories" target="_blank" rel="noopener">Explore related repositories ↗</a>'
    st.markdown(f'<div class="project" style="--accent:{accent}"><div class="project-icon"><span>{mark}</span></div><div class="type">{kind}</div><h3>{title}</h3><p>{description}</p><div class="tags">{tags}</div>{link}</div>', unsafe_allow_html=True)

st.markdown('<div id="top"></div><div class="topbar"><div class="brand">MR<span>.</span> &nbsp; MUHAMMAD RAFIQUE</div><div class="navlinks"><a href="#about">ABOUT</a><a href="#projects">PROJECTS</a><a href="#skills">SKILLS</a><a href="#experience">EXPERIENCE</a><a href="#education">EDUCATION</a><a href="#contact">CONTACT</a></div></div>', unsafe_allow_html=True)
nav_a, nav_b = st.columns(2, gap="small")
with nav_a:
    st.page_link(ROOT / "pages" / "1_Project_Lab.py", label="✦ Explore Project Lab")
with nav_b:
    st.page_link(ROOT / "pages" / "2_GitHub_Showcase.py", label="⌘ GitHub Showcase")

left, right = st.columns([1.18, .92], gap="large", vertical_alignment="center")
with left:
    st.markdown(f'<div class="hero"><div class="hero-label"><span class="live-dot"></span> A-LEVEL STUDENT · AI & DATA SCIENCE · SOFTWARE BUILDER</div><h1>I build<br><span class="line-two">useful things</span><br>with intelligent tech.</h1><div class="lead">I’m Muhammad Rafique — an A-Level student exploring Artificial Intelligence, Data Science and software engineering. I learn by building practical projects, experimenting with data and turning ideas into useful digital products.</div><div class="pills"><span class="pill">Mathematics</span><span class="pill">Physics</span><span class="pill">Computer Science</span><span class="pill">Python</span><span class="pill">AI & Machine Learning</span><span class="pill">Data Analysis</span></div><a class="btn primary" href="#projects">Explore selected work ↗</a><a class="btn" href="{GITHUB}" target="_blank" rel="noopener">GitHub ↗</a><a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn ↗</a><p style="font:500 10px DM Mono;margin-top:18px;color:#7a7d88">THINK CLEARLY. BUILD USEFULLY. KEEP EXPLORING.</p></div>', unsafe_allow_html=True)
with right:
    if ART.exists():
        art_data = base64.b64encode(ART.read_bytes()).decode("utf-8")
        st.markdown(f'<div class="hero-art"><div class="art-sticker one">IDEAS → IMPACT</div><div class="art-sticker two">AI / DATA / CODE</div><img src="data:image/svg+xml;base64,{art_data}" alt="Colourful editorial illustration of a creative AI and data workspace, featuring a laptop, colourful interface panels, data charts and orbiting idea symbols"></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="hero-art" style="padding:80px;text-align:center;font:700 70px Space Grotesk;color:#ff5b35">MR.</div>', unsafe_allow_html=True)

st.markdown('<div class="marquee"><div class="marquee-track"><span>BUILD WITH CURIOSITY <i>✳</i></span><span>AI & INTELLIGENT LEARNING <i>✳</i></span><span>DATA-DRIVEN THINKING <i>✳</i></span><span>SOFTWARE CRAFT <i>✳</i></span><span>BUILD WITH CURIOSITY <i>✳</i></span><span>AI & INTELLIGENT LEARNING <i>✳</i></span><span>DATA-DRIVEN THINKING <i>✳</i></span><span>SOFTWARE CRAFT <i>✳</i></span></div></div>', unsafe_allow_html=True)

st.markdown('<div class="section-kicker">AT A GLANCE / THE WORK SO FAR</div>', unsafe_allow_html=True)
metric_cols = st.columns(4, gap="medium")
for col, (value, label) in zip(metric_cols, [("8+","Selected projects"),("3","Live applications"),("38,964","Rows in a data pipeline test"),("3","A-Level subjects")]):
    with col:
        st.metric(label, value)

st.markdown('<div id="about"></div>', unsafe_allow_html=True)
heading("01 / About", "Curiosity, meet execution.", "Academic foundations, independent learning and practical technology projects.")
a, b = st.columns([1.15, .85], gap="large")
with a:
    st.markdown('<div class="panel accent-orange"><h3>Who I am</h3><p>I am an A-Level student with a growing passion for Artificial Intelligence, Data Science and software engineering. My learning journey combines formal study, independent exploration and practical application development across Python, data analysis and machine learning.</p><br><p>I believe strong technology is built through curiosity, careful problem-solving and consistent experimentation. That is why I focus on creating projects, documenting what I learn and improving each version.</p><br><p>My long-term direction is to study computing and artificial intelligence, deepen my technical foundations and contribute to useful, responsible technology.</p></div>', unsafe_allow_html=True)
with b:
    st.markdown('<div class="panel accent-blue"><h3>What drives my work</h3><p><b style="color:#ff5b35">01 · Learn</b><br>Strengthen foundations in mathematics, computing and AI.</p><br><p><b style="color:#3e57f4">02 · Build</b><br>Turn ideas into working applications and data-driven tools.</p><br><p><b style="color:#188f82">03 · Contribute</b><br>Use technology, collaboration and education to create positive impact.</p></div>', unsafe_allow_html=True)

st.markdown('<div id="projects"></div>', unsafe_allow_html=True)
heading("02 / Selected work", "Projects with a purpose.", "Live applications, data workflows and machine-learning experiments — built through curiosity and iteration.")
projects = [
    ("EduBridge AI","AI · EdTech · Live","An AI-powered education platform designed to support learners through subject-focused assistance, learning navigation and research-oriented tools.",["Python","Streamlit","Supabase","AI","APIs"],"https://educationbridge-ai.streamlit.app/","EDU"),
    ("Thor-Dataflow","Data workflows · Live","A data workflow application for uploading datasets, performing analysis and turning structured data into useful outputs.",["Python","Data processing","Analytics"],"https://muhammadrafique.pythonanywhere.com/","DATA"),
    ("Student Management System","Application development · Live","A web-based student management solution designed to organize student information and simplify academic administration workflows.",["Python","Streamlit","Application design"],"https://student-manaagement-system.streamlit.app/","SMS"),
    ("FastAPI CSV Data Pipeline","Backend · Data processing","An API-based CSV processing pipeline tested with a dataset containing 38,964 rows and 22 columns.",["Python","FastAPI","Pandas","REST API"],None,"API"),
    ("Used-Car Analysis & Model Training","Data science · ML","A project exploring used-car data, feature preparation and model training to investigate patterns in vehicle pricing.",["Python","Pandas","NumPy","Scikit-learn"],None,"ML"),
    ("Employee Attrition Predictor","Machine learning","A predictive modelling project exploring employee data and factors associated with attrition, from preparation through model experimentation.",["Python","Pandas","Scikit-learn"],None,"AI"),
    ("Iris Flower Classification","ML · Classification","A foundational classification project using flower measurements to explore supervised learning and model evaluation.",["Python","Pandas","Scikit-learn"],None,"IRIS"),
    ("Car Classification & Gold Dataset Analysis","Data analysis · ML","Learning projects exploring structured datasets, classification workflows and practical data analysis techniques.",["Python","Pandas","Visualization","ML"],None,"DS"),
]
filter_col, search_col = st.columns([.8, 1.2], gap="medium")
with filter_col:
    selected_filter = st.selectbox("Filter projects", ["All projects","Live applications","AI & machine learning","Data & backend"])
with search_col:
    search_query = st.text_input("Search the project library", placeholder="Try Python, AI, API, education...")
if selected_filter == "Live applications":
    visible = [p for p in projects if p[4]]
elif selected_filter == "AI & machine learning":
    visible = [p for p in projects if any(k in p[1].lower() for k in ("ai","machine","ml")) or p[5] in ("ML","AI","IRIS")]
elif selected_filter == "Data & backend":
    visible = [p for p in projects if any(k in p[1].lower() for k in ("data","backend")) or p[5] in ("DATA","API","DS")]
else:
    visible = projects
if search_query.strip():
    term = search_query.strip().lower()
    visible = [p for p in visible if term in " ".join([p[0],p[1],p[2]," ".join(p[3])]).lower()]
st.caption(f"Showing {len(visible)} of {len(projects)} selected projects")
for start in range(0, len(visible), 2):
    c1, c2 = st.columns(2, gap="large")
    for col, item in zip((c1,c2), visible[start:start+2]):
        with col:
            project_card(item, projects.index(item))
with st.expander("How selected projects are structured", expanded=False):
    st.markdown("**EduBridge AI — simplified product flow**")
    st.markdown('<div class="arch"><span>Student</span><b>→</b><span>Streamlit interface</span><b>→</b><span>AI & learning tools</span><b>→</b><span>Supabase / external data</span></div>', unsafe_allow_html=True)
    st.markdown("**Data pipeline — simplified processing flow**")
    st.markdown('<div class="arch"><span>CSV upload</span><b>→</b><span>Validation</span><b>→</b><span>Data processing</span><b>→</b><span>Analysis & output</span></div>', unsafe_allow_html=True)
    st.caption("These are high-level portfolio diagrams, not claims that every project uses an identical internal architecture.")

st.markdown('<div id="skills"></div>', unsafe_allow_html=True)
heading("03 / Technical toolkit", "A toolkit in progress.", "A growing stack across programming, data, AI and product development — built through coursework and hands-on experimentation.")
skills = [
    ("Programming","Python · SQL fundamentals · OOP · Problem solving","#ff5b35"),
    ("Data & analytics","Pandas · NumPy · Data cleaning · EDA · CSV workflows","#3e57f4"),
    ("Machine learning","Scikit-learn · Classification · Regression · Evaluation","#9b69f7"),
    ("Web & backend","Streamlit · Flask · FastAPI · REST APIs · HTML/CSS","#159b8d"),
    ("Databases & tools","SQLAlchemy · Supabase · Git · GitHub · Notebooks","#d08b1c"),
    ("AI & research","AI application concepts · Prompt design · Research workflows","#db5684"),
]
skill_cols = st.columns(3, gap="medium")
for i, (name, description, accent) in enumerate(skills):
    with skill_cols[i % 3]:
        st.markdown(f'<div class="skill" style="--accent:{accent}"><h3>{name}</h3><p>{description}</p></div>', unsafe_allow_html=True)

st.markdown('<div id="experience"></div>', unsafe_allow_html=True)
heading("04 / Experience & community", "Learning beyond the classroom.", "Internships, digital volunteering and structured technology training that connect learning with real-world environments.")
e1, e2 = st.columns(2, gap="large")
with e1:
    st.markdown('<div class="panel"><h3>Professional experience</h3><div class="timeline"><div class="event" style="--event:#ff5b35"><strong>Company Internship</strong><span>Multi-month experience</span><p>Practical exposure to website-related work, AI tasks and data analysis.</p></div><div class="event" style="--event:#3e57f4"><strong>Capsic Internship</strong><span>Two-month internship</span><p>Additional workplace exposure and practical learning through an internship experience.</p></div><div class="event" style="--event:#9b69f7"><strong>Call-centre Internship</strong><span>Workplace experience</span><p>Experience in a professional environment alongside exposure to website, AI and data-related tasks.</p></div></div></div>', unsafe_allow_html=True)
with e2:
    st.markdown('<div class="panel"><h3>Community & learning</h3><div class="timeline"><div class="event" style="--event:#159b8d"><strong>Alkhidmat Digital Ambassador</strong><span>Digital volunteering</span><p>Supporting digital awareness and online campaign activities through volunteering.</p></div><div class="event" style="--event:#d08b1c"><strong>Saylani / SMIT — AI & Data Science</strong><span>Class component completed</span><p>Completed the class component of an AI and Data Science learning programme.</p></div><div class="event" style="--event:#db5684"><strong>Independent project learning</strong><span>Ongoing</span><p>Building Python, data science and AI projects while continuing A-Level studies.</p></div></div></div>', unsafe_allow_html=True)

st.markdown('<div id="education"></div>', unsafe_allow_html=True)
heading("05 / Education", "Foundations for what’s next.", "My current academic focus combines mathematical reasoning, physical principles and computational thinking.")
x, y = st.columns(2, gap="large")
with x:
    st.markdown('<div class="edu" style="--accent:#ff5b35"><strong>Cambridge International A Levels</strong><p>Current studies</p><p>Mathematics · Physics · Computer Science</p></div>', unsafe_allow_html=True)
with y:
    st.markdown('<div class="edu" style="--accent:#3e57f4"><strong>Cambridge O Levels</strong><p>Completed as a private candidate</p><p>Cambridge International education</p></div>', unsafe_allow_html=True)
st.markdown('<div style="height:12px"></div><div class="edu" style="--accent:#159b8d"><strong>Additional technical learning</strong><p>Artificial Intelligence & Data Science training — Saylani Mass IT Training (SMIT).</p></div>', unsafe_allow_html=True)

st.markdown('<div id="now"></div>', unsafe_allow_html=True)
heading("06 / Current direction", "The next things to explore.", "The interests connecting my studies, experiments and next projects.")
now_cols = st.columns(3, gap="medium")
now_items = [
    ("AI & intelligent learning","Exploring useful AI experiences, learning tools and responsible product design.","#ff5b35"),
    ("Data systems","Strengthening data preparation, APIs, analytics and reliable workflows.","#3e57f4"),
    ("Software craftsmanship","Improving interfaces, maintainable Python applications and end-to-end delivery.","#159b8d"),
]
for col, (title, desc, accent) in zip(now_cols, now_items):
    with col:
        st.markdown(f'<div class="panel" style="border-top:5px solid {accent}"><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

heading("07 / Certifications & workshops", "Keep learning. Keep making.", "Selected learning experiences and certificates.")
certs = [
    ("HP","HP learning and skills certificate","01","#ff5b35"),
    ("Kaggle","Kaggle learning certificate","02","#3e57f4"),
    ("TED-Ed","TED-Ed Idea Workshop","03","#9b69f7"),
    ("Saylani / SMIT","AI & Data Science training","04","#159b8d"),
]
cert_cols = st.columns(4, gap="small")
for col, (name, detail, number, accent) in zip(cert_cols, certs):
    with col:
        st.markdown(f'<div class="cert" style="--accent:{accent}"><div class="cert-mark">LEARNING RECORD / {number}</div><h3>{name}</h3><p>{detail}</p></div>', unsafe_allow_html=True)

st.markdown('<div id="contact"></div>', unsafe_allow_html=True)
heading("08 / Contact", "Have an idea? Let’s connect.", "For collaboration, project discussions, learning opportunities or professional networking.")
st.markdown(f'<div class="contact"><div class="eyebrow">MUHAMMAD RAFIQUE · RAFIQUEE</div><h2>Good ideas deserve to be built.</h2><p>Explore my work, follow my learning journey or reach out through my professional profiles.</p><a class="btn primary" href="{LINKEDIN}" target="_blank" rel="noopener">Connect on LinkedIn ↗</a><a class="btn" href="{GITHUB}" target="_blank" rel="noopener">Explore GitHub ↗</a><a class="btn" href="{EMAIL}">Send an email ↗</a></div>', unsafe_allow_html=True)
st.markdown('<div class="footer">© 2026 Muhammad Rafique · Designed with curiosity. Built with intention.</div>', unsafe_allow_html=True)
