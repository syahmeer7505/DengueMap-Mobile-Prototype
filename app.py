
import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="DengueMap", page_icon="🦟", layout="centered", initial_sidebar_state="collapsed")

# --- Wireframe-faithful styling: monochrome, compact mobile layout ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root { --ink:#17212b; --muted:#697586; --line:#d7dce2; --soft:#f4f6f8; --accent:#176f68; }
html, body, [class*="css"] { font-family: Inter, sans-serif; }
.stApp { background:#f2f4f6; color:var(--ink); }
.block-container { max-width:520px !important; padding:1.0rem .85rem 6rem !important; }
header, footer, #MainMenu {visibility:hidden;}
h1,h2,h3,p { color:var(--ink); }
.brand { display:flex; align-items:center; gap:9px; font-weight:800; font-size:1.12rem; margin:.15rem 0 1rem; }
.brand-mark { width:30px;height:30px;border:1.5px solid #8c969f;border-radius:9px;display:flex;align-items:center;justify-content:center;background:#fff; }
.screen-title {font-size:1.48rem;font-weight:800;letter-spacing:-.04em;margin:.15rem 0 .15rem;}
.sub {color:#697586;font-size:.82rem;margin-bottom:1rem;}
.card {background:#fff;border:1px solid #d7dce2;border-radius:14px;padding:13px 14px;margin:7px 0;box-shadow:0 1px 1px rgba(20,30,40,.025);}
.metric-label {font-size:.72rem;color:#596574;margin-bottom:6px;}
.metric-value {font-size:1.55rem;font-weight:800;line-height:1;}
.section-title {font-weight:750;font-size:.92rem;margin:1.15rem 0 .45rem;}
.pill {display:inline-block;border:1px solid #d7dce2;border-radius:99px;padding:5px 10px;font-size:.72rem;color:#47515d;background:#fff;margin-right:4px;}
.notice {background:#f6f7f8;border:1px solid #d7dce2;border-radius:12px;padding:12px;color:#4b5563;font-size:.82rem;}
.mapbox {position:relative;height:245px;border:1px solid #d5d9de;border-radius:12px;background-color:#f1f2f3;overflow:hidden;margin:8px 0;}
.road {position:absolute;height:7px;background:#d1d5d9;border-radius:20px;transform-origin:left center;}
.road.r1 {width:110%;left:-5%;top:58%;transform:rotate(-15deg);}
.road.r2 {width:95%;left:16%;top:92%;transform:rotate(-62deg);}
.road.r3 {width:90%;left:45%;top:8%;transform:rotate(84deg);}
.road.r4 {width:75%;left:5%;top:30%;transform:rotate(0deg);height:1px;background:#d9dde1;}
.road.r5 {width:80%;left:10%;top:75%;transform:rotate(0deg);height:1px;background:#d9dde1;}
.road.r6 {width:1px;height:100%;left:30%;top:0;background:#d9dde1;}
.road.r7 {width:1px;height:100%;left:70%;top:0;background:#d9dde1;}
.pin {position:absolute;width:25px;height:25px;border-radius:50%;background:#858b91;color:white;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;border:2px solid white;box-shadow:0 1px 3px #9aa0a6;}
.pin.a {left:22%;top:34%;}.pin.b {left:52%;top:58%;}.pin.c {left:75%;top:25%;}
.legend-dot {display:inline-block;width:10px;height:10px;border-radius:50%;background:#858b91;margin-right:6px;}
.bottom-nav {position:fixed;bottom:0;left:50%;transform:translateX(-50%);width:min(100%,520px);background:rgba(255,255,255,.98);border:1px solid #d9dde2;border-bottom:0;border-radius:16px 16px 0 0;padding:8px 5px 12px;z-index:999;}
.navitem {font-size:.65rem;text-align:center;color:#65707b;line-height:1.3;}
.navicon {font-size:1.15rem;display:block;margin-bottom:2px;}
.stButton>button {border-radius:10px;border:1px solid #cfd5db;background:#fff;color:#17212b;font-weight:600;min-height:2.55rem;}
.stButton>button[kind="primary"] {background:#176f68;border-color:#176f68;color:white;}
div[data-testid="stTextInput"] input, div[data-testid="stSelectbox"] div, div[data-testid="stTextArea"] textarea {border-radius:10px;}
label {font-size:.78rem !important;color:#4f5b67 !important;}
div[data-testid="stMetric"] {background:#fff;border:1px solid #d7dce2;border-radius:13px;padding:12px;}
div[data-testid="stMetric"] label {font-size:.72rem !important;}
div[data-testid="stMetric"] [data-testid="stMetricValue"] {font-size:1.45rem;}
hr {border-color:#e2e5e8;}
.small-muted {font-size:.72rem;color:#76818d;}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state: st.session_state.page = "Home"
if "report_stage" not in st.session_state: st.session_state.report_stage = "form"
if "report" not in st.session_state:
    st.session_state.report = {"location":"Area A","district":"District X","category":"Standing water","observed":date(2026,12,28),"description":"","photo":None}
if "map_search" not in st.session_state: st.session_state.map_search = ""
if "submitted" not in st.session_state: st.session_state.submitted = False

def go(page):
    st.session_state.page = page
    st.rerun()

def header(title, subtitle):
    st.markdown('<div class="brand"><span class="brand-mark">🦟</span><span>DengueMap</span></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="screen-title">{title}</div><div class="sub">{subtitle}</div>', unsafe_allow_html=True)

def map_art(selected="A"):
    st.markdown(f"""
    <div class="mapbox">
      <div class="road r1"></div><div class="road r2"></div><div class="road r3"></div>
      <div class="road r4"></div><div class="road r5"></div><div class="road r6"></div><div class="road r7"></div>
      <div class="pin a">A</div><div class="pin b">B</div><div class="pin c">C</div>
    </div>""", unsafe_allow_html=True)

def bottom_nav():
    st.markdown('<div class="bottom-nav">', unsafe_allow_html=True)
    cols = st.columns(5)
    items = [("⌂","Home"),("▣","Map"),("＋","Report"),("▤","Campaigns"),("•••","More")]
    for col,(ico,label) in zip(cols,items):
        with col:
            active = (label == st.session_state.page) or (label=="Report" and st.session_state.page in ["Review Report","Report Submitted"]) or (label=="More" and st.session_state.page=="Prevention Guide")
            if st.button(f"{ico}  {label}", key=f"nav_{label}", use_container_width=True, type="primary" if active else "secondary"):
                if label=="Report":
                    st.session_state.report_stage="form"
                    go("Report Observation")
                elif label=="More": go("Prevention Guide")
                else: go(label)
    st.markdown('</div>', unsafe_allow_html=True)

# --- HOME DASHBOARD ---
if st.session_state.page == "Home":
    header("Home Dashboard","Dengue monitoring overview")
    c1,c2 = st.columns(2)
    with c1: area = st.selectbox("Area",["All areas","Area A","Area B","Area C"],label_visibility="visible")
    with c2: period = st.selectbox("Period",["7 days","30 days","90 days"])
    st.caption("Illustrative sample figures — not official dengue surveillance data.")
    m1,m2 = st.columns(2)
    with m1: st.metric("Reported cases","128")
    with m2: st.metric("Areas to monitor","06")
    m3,m4 = st.columns(2)
    with m3: st.metric("Reports reviewed","42")
    with m4: st.metric("Campaigns","09")
    st.markdown('<div class="section-title">Dengue activity map</div>',unsafe_allow_html=True)
    map_art()
    if st.button("Explore activity map",use_container_width=True): go("Map")
    st.markdown('<div class="section-title">Campaign activities by type</div>',unsafe_allow_html=True)
    st.markdown("""
    <div class="card"><div class="metric-label">Inspection</div><div style="height:8px;background:#eceff1;border-radius:8px"><div style="width:48%;height:8px;background:#92999f;border-radius:8px"></div></div>
    <div class="metric-label" style="margin-top:12px">Awareness</div><div style="height:8px;background:#eceff1;border-radius:8px"><div style="width:78%;height:8px;background:#6f777f;border-radius:8px"></div></div></div>
    """,unsafe_allow_html=True)
    if st.button("View campaigns",use_container_width=True): go("Campaigns")

# --- MAP AND EMPTY STATE ---
elif st.session_state.page == "Map":
    header("Dengue Activity Map","Explore reports by location")
    query = st.text_input("Search area or district",placeholder="⌕  Search area or district",key="map_search")
    c1,c2 = st.columns(2)
    with c1: st.selectbox("Area",["All areas","Area A","Area B","Area C"])
    with c2: st.selectbox("Period",["30 days","7 days","90 days"])
    if query.strip().lower() in ["area z","z","no result","unknown"]:
        go_empty = True
    else: go_empty = False
    if go_empty:
        st.markdown('<div class="card" style="text-align:center;padding:30px 16px"><div style="font-size:2rem">⌕</div><b>No reports found</b><p class="small-muted">Try another area or clear your filters.</p></div>',unsafe_allow_html=True)
        if st.button("Clear filters",type="primary",use_container_width=True):
            st.session_state.map_search=""
            st.rerun()
    else:
        map_art()
        st.markdown('<div class="section-title">Map legend</div>',unsafe_allow_html=True)
        l1,l2,l3 = st.columns(3)
        with l1: st.markdown('<span class="legend-dot"></span><span class="small-muted">Reports to review</span>',unsafe_allow_html=True)
        with l2: st.markdown('<span class="legend-dot"></span><span class="small-muted">Under monitoring</span>',unsafe_allow_html=True)
        with l3: st.markdown('<span class="legend-dot"></span><span class="small-muted">Reviewed area</span>',unsafe_allow_html=True)
        st.markdown('<div class="card"><div class="metric-label">Selected area</div><b>Area A</b><p class="small-muted">District X · 3 sample observations</p></div>',unsafe_allow_html=True)
        st.markdown("**Select a map marker**")
        p1,p2,p3=st.columns(3)
        for col,letter,cat in [(p1,"A","Standing water"),(p2,"B","Potential breeding site"),(p3,"C","Awareness activity")]:
            with col:
                if st.button(f"Marker {letter}",use_container_width=True):
                    st.session_state.selected_marker=letter
        marker=st.session_state.get("selected_marker","A")
        st.info(f"Marker {marker} selected · { {'A':'Standing water · Pending review','B':'Potential breeding site · Under monitoring','C':'Awareness activity · Reviewed'}[marker] }")

# --- REPORT FLOW ---
elif st.session_state.page == "Report Observation":
    header("Report Observation","Share a possible breeding site")
    st.caption("This is a mock reporting workflow for peer testing. Do not submit real personal or sensitive information.")
    with st.form("report_form"):
        st.markdown("**Photo (optional)**")
        photo = st.file_uploader("Upload a photo",type=["png","jpg","jpeg"],label_visibility="collapsed")
        location = st.selectbox("Location *",["Area A","Area B","Area C"])
        district = st.selectbox("District",["District X","District Y","District Z"])
        category = st.selectbox("Observation category *",["Standing water","Uncovered water container","Blocked drain","Discarded items","Other"])
        observed = st.date_input("Date observed *",value=date(2026,12,28))
        description = st.text_area("Description",placeholder="Briefly describe the observation...",height=90)
        submitted = st.form_submit_button("Review report",type="primary",use_container_width=True)
        if submitted:
            st.session_state.report={"location":location,"district":district,"category":category,"observed":observed,"description":description,"photo":photo.name if photo else None}
            st.session_state.page="Review Report"
            st.rerun()

elif st.session_state.page == "Review Report":
    header("Review Report","Check details before submitting")
    r=st.session_state.report
    st.markdown('<div class="card">',unsafe_allow_html=True)
    st.markdown(f"**Location**  \n{r['location']}, {r['district']}")
    st.markdown(f"**Observation category**  \n{r['category']}")
    st.markdown(f"**Date observed**  \n{r['observed'].strftime('%d %b %Y')}")
    st.markdown(f"**Description**  \n{r['description'] or 'No description provided'}")
    st.markdown(f"**Photo**  \n{r['photo'] or 'No photo attached'}")
    st.markdown('</div>',unsafe_allow_html=True)
    st.warning("This sample report will be marked as pending review. It is not sent to a government agency.")
    a,b=st.columns(2)
    with a:
        if st.button("Go back",use_container_width=True): go("Report Observation")
    with b:
        if st.button("Confirm",type="primary",use_container_width=True):
            st.session_state.page="Report Submitted"
            st.rerun()

elif st.session_state.page == "Report Submitted":
    header("Report Submitted","Submission confirmation")
    st.markdown('<div class="card" style="text-align:center;padding:25px 14px"><div style="font-size:2.2rem">✓</div><h3>Submitted successfully!</h3><p class="small-muted">Your demonstration report has been recorded in this session.</p><div style="font-weight:800;font-size:1.25rem">OBS-001</div><span class="pill">Pending review</span></div>',unsafe_allow_html=True)
    st.info("For this academic prototype, the report is simulated and is not shared with an authority.")
    if st.button("View my reports",use_container_width=True):
        st.markdown("**My reports**")
        st.write("OBS-001 · Pending review · Sample report")
    if st.button("Back to Home",type="primary",use_container_width=True):
        st.session_state.report_stage="form"
        go("Home")

# --- CAMPAIGNS ---
elif st.session_state.page == "Campaigns":
    header("Campaigns","Join dengue prevention activities")
    search=st.text_input("Search campaigns",placeholder="Search campaigns...")
    tab=st.radio("Campaign filter",["All","Upcoming"],horizontal=True,label_visibility="collapsed")
    campaigns=[
        ("Community Cleanup","Community activity","Upcoming","Area A","Remove items that may collect stagnant water."),
        ("Dengue Awareness Talk","Awareness session","Upcoming","District X","Learn about dengue prevention and warning signs."),
        ("Breeding Site Inspection","Inspection","Completed","Area B","Demonstration of identifying potential breeding sites.")
    ]
    shown=[x for x in campaigns if (not search or search.lower() in " ".join(x).lower()) and (tab=="All" or x[2]=="Upcoming")]
    for name,kind,status,place,desc in shown:
        st.markdown(f'<div class="card"><div style="display:flex;justify-content:space-between;gap:8px"><b>{name}</b><span class="pill">{status}</span></div><div class="small-muted">{kind} · {place}</div><p style="font-size:.82rem;margin:.55rem 0 0">{desc}</p></div>',unsafe_allow_html=True)
    if not shown: st.info("No campaigns match your search.")

# --- PREVENTION GUIDE ---
elif st.session_state.page == "Prevention Guide":
    header("Prevention Guide","Your weekly prevention checklist")
    st.markdown('<div class="card"><div style="height:105px;border-radius:10px;background:#eceff1;display:flex;align-items:center;justify-content:center;color:#78828c;font-weight:700">Awareness image</div><p class="small-muted">Simple actions can help reduce mosquito breeding opportunities.</p></div>',unsafe_allow_html=True)
    st.markdown("**Weekly prevention checklist**")
    tasks=[
        "Check and remove stagnant water around your home.",
        "Cover water storage containers tightly.",
        "Clear drains and dispose of items that collect rainwater.",
        "Use mosquito repellent and wear suitable clothing."
    ]
    for i,t in enumerate(tasks,1):
        st.checkbox(f"{i:02d}  {t}",key=f"guide_{i}")
    st.markdown('<div class="section-title">Know the warning signs</div>',unsafe_allow_html=True)
    st.markdown('<div class="notice">Seek medical assessment if you develop symptoms such as high fever, severe headache, pain behind the eyes, muscle or joint pain, rash, or persistent vomiting. Severe abdominal pain, bleeding, difficulty breathing or extreme drowsiness require urgent medical attention. This guide is educational and does not replace professional care.</div>',unsafe_allow_html=True)
    st.markdown('<div class="section-title">Learn more</div><div class="small-muted">Refer to official public-health sources such as Malaysia Ministry of Health (KKM) for current dengue guidance.</div>',unsafe_allow_html=True)

bottom_nav()
