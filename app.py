"""
🐄 Dairy Cow Dashboard
──────────────────────
Mobile-first Streamlit app for looking up cow records by RFID Tag No.
"""

import streamlit as st
from data_loader import (
    load_config,
    load_workbook,
    fetch_cow_profile,
    fetch_calving_details,
    fetch_breeding_details,
    fetch_pregnancy_details,
)

# ──────────────────────────────────────────────────────────────
# PAGE CONFIG & CUSTOM CSS
# ──────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Dairy Cow Dashboard",
    page_icon="🐄",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Green agricultural palette
# Primary:  #2E7D32 (deep leaf green)
# Surface:  #F1F8E9 (pale lime wash)
# Card BG:  #FFFFFF
# Accent:   #558B2F (olive green)
# Text:     #1B5E20 (dark green)
# Muted:    #7CB342 (light green for tags)
# Warning:  #E65100 (amber-orange for alerts)

st.markdown("""
<style>
    /* ── Base ── */
    .stApp {
        background-color: #F1F8E9;
    }
    
    /* ── Header banner ── */
    .app-header {
        background: linear-gradient(135deg, #2E7D32, #558B2F);
        color: #fff;
        padding: 1.25rem 1rem;
        border-radius: 0 0 1rem 1rem;
        margin: -1rem -1rem 1.5rem -1rem;
        text-align: center;
    }
    .app-header h1 {
        margin: 0;
        font-size: 1.5rem;
        font-weight: 700;
        letter-spacing: 0.02em;
    }
    .app-header p {
        margin: 0.25rem 0 0 0;
        font-size: 0.85rem;
        opacity: 0.85;
    }

    /* ── Section cards ── */
    .section-card {
        background: #FFFFFF;
        border: 1px solid #C5E1A5;
        border-radius: 0.75rem;
        padding: 1rem 1rem 0.75rem 1rem;
        margin-bottom: 1rem;
        box-shadow: 0 1px 4px rgba(46,125,50,0.08);
    }
    .section-title {
        font-size: 1rem;
        font-weight: 700;
        color: #2E7D32;
        margin-bottom: 0.75rem;
        padding-bottom: 0.4rem;
        border-bottom: 2px solid #A5D6A7;
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }

    /* ── Key-value rows ── */
    .kv-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.5rem 1rem;
    }
    .kv-item {
        display: flex;
        flex-direction: column;
    }
    .kv-label {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #689F38;
        font-weight: 600;
    }
    .kv-value {
        font-size: 0.95rem;
        color: #1B5E20;
        font-weight: 500;
    }
    .kv-full {
        grid-column: 1 / -1;
    }

    /* ── Badge chips ── */
    .badge-yes {
        display: inline-block;
        background: #C8E6C9;
        color: #2E7D32;
        padding: 0.15rem 0.6rem;
        border-radius: 1rem;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .badge-no {
        display: inline-block;
        background: #FFCCBC;
        color: #BF360C;
        padding: 0.15rem 0.6rem;
        border-radius: 1rem;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* ── Pregnancy highlight ── */
    .pregnancy-highlight {
        background: linear-gradient(135deg, #E8F5E9, #DCEDC8);
        border: 1.5px solid #81C784;
        border-radius: 0.75rem;
        padding: 1rem;
        margin-bottom: 1rem;
        text-align: center;
    }
    .pregnancy-highlight .due-date {
        font-size: 1.4rem;
        font-weight: 700;
        color: #2E7D32;
    }

    /* ── Table styling ── */
    .styled-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        font-size: 0.8rem;
        overflow-x: auto;
    }
    .styled-table th {
        background: #E8F5E9;
        color: #2E7D32;
        font-weight: 600;
        text-transform: uppercase;
        font-size: 0.65rem;
        letter-spacing: 0.05em;
        padding: 0.5rem 0.4rem;
        border-bottom: 2px solid #A5D6A7;
        text-align: left;
        white-space: nowrap;
    }
    .styled-table td {
        padding: 0.45rem 0.4rem;
        color: #1B5E20;
        border-bottom: 1px solid #E8F5E9;
        white-space: nowrap;
    }
    .styled-table tr:last-child td {
        border-bottom: none;
    }
    .table-scroll {
        overflow-x: auto;
        -webkit-overflow-scrolling: touch;
    }

    /* ── Not-found state ── */
    .not-found {
        text-align: center;
        padding: 2rem 1rem;
        color: #689F38;
    }
    .not-found .emoji {
        font-size: 3rem;
        margin-bottom: 0.5rem;
    }

    /* ── Image placeholder ── */
    .img-placeholder {
        background: #E8F5E9;
        border: 2px dashed #A5D6A7;
        border-radius: 0.5rem;
        height: 100px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #81C784;
        font-size: 0.75rem;
        text-align: center;
    }

    /* ── Hide default Streamlit chrome for cleaner mobile look ── */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}

    /* ── Streamlit input overrides ── */
    .stTextInput > div > div > input {
        border-color: #A5D6A7 !important;
        border-radius: 0.5rem !important;
        font-size: 1.1rem !important;
        padding: 0.6rem 0.75rem !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #2E7D32 !important;
        box-shadow: 0 0 0 2px rgba(46,125,50,0.2) !important;
    }
    .stButton > button {
        background: #2E7D32 !important;
        color: #fff !important;
        border: none !important;
        border-radius: 0.5rem !important;
        font-weight: 600 !important;
        width: 100% !important;
        padding: 0.55rem !important;
    }
    .stButton > button:hover {
        background: #1B5E20 !important;
    }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# HEADER
# ──────────────────────────────────────────────────────────────

st.markdown("""
<div class="app-header">
    <h1>🐄 Dairy Cow Dashboard</h1>
    <p>Enter Tag No. to view complete cow records</p>
</div>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# SEARCH INPUT
# ──────────────────────────────────────────────────────────────

tag_input = st.text_input(
    "Tag No. (RFID)",
    placeholder="e.g. 9999",
    label_visibility="collapsed",
)

search_clicked = st.button("🔍  Look Up")


# ──────────────────────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────────────────────

def _fmt_date(d) -> str:
    if d is None:
        return "—"
    return d.strftime("%d %b %Y")


def _badge(val: str) -> str:
    cls = "badge-yes" if val == "Y" else "badge-no"
    label = "Yes" if val == "Y" else "No"
    return f'<span class="{cls}">{label}</span>'


def _kv(label: str, value, full_width: bool = False) -> str:
    cls = "kv-item kv-full" if full_width else "kv-item"
    return f'<div class="{cls}"><span class="kv-label">{label}</span><span class="kv-value">{value}</span></div>'


# ──────────────────────────────────────────────────────────────
# RENDER SECTIONS
# ──────────────────────────────────────────────────────────────

def render_profile(profile: dict):
    st.markdown(f"""
    <div class="section-card">
        <div class="section-title">🏷️ Cow Profile</div>
        <div class="kv-grid">
            {_kv("Tag No.", profile["tag_no"])}
            {_kv("Name", profile["name"])}
            {_kv("Date of Birth", _fmt_date(profile["date_of_birth"]))}
            {_kv("Age", f'{profile["age_years"]}y {profile["age_months"]}m')}
            {_kv("Dam Name", profile["dam_name"])}
            {_kv("Dam Yield (ltrs)", f'{profile["dam_yield"]:,.1f}')}
            {_kv("Sire Name", profile["sire_name"], full_width=True)}
            {_kv("Machine Milking", _badge(profile["adapted_machine_milking"]))}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Image section
    images = profile.get("images", {})
    cols = st.columns(3)
    labels = [("front", "Front View"), ("back", "Back View"), ("side", "Side View")]
    for col, (key, label) in zip(cols, labels):
        with col:
            img = images.get(key)
            if img:
                st.image(img, caption=label, use_container_width=True)
            else:
                st.markdown(f'<div class="img-placeholder">📷<br>{label}<br>not available</div>',
                            unsafe_allow_html=True)


def render_calving(records: list[dict]):
    if not records:
        return

    rows = ""
    for r in records:
        rows += f"""<tr>
            <td>{r['lactation_no']}</td>
            <td>{r['services_per_conception']}</td>
            <td>{_fmt_date(r['date_of_calving'])}</td>
            <td>{r['calf_weight_kg']}</td>
            <td>{r['rop']}</td>
            <td>{r['lactation_length_days']}</td>
            <td>{_fmt_date(r['lactation_start'])}</td>
            <td>{_fmt_date(r['lactation_end']) if r['lactation_end'] else 'Ongoing'}</td>
            <td>{r['total_yield_ltrs']:,.1f}</td>
            <td>{r['avg_yield_per_day']:.2f}</td>
        </tr>"""

    st.markdown(f"""
    <div class="section-card">
        <div class="section-title">🍼 Calving &amp; Lactation Details</div>
        <div class="table-scroll">
            <table class="styled-table">
                <thead><tr>
                    <th>Lact #</th>
                    <th>Svc/Con</th>
                    <th>Calving Date</th>
                    <th>Calf Wt (kg)</th>
                    <th>ROP</th>
                    <th>Lact Days</th>
                    <th>Start</th>
                    <th>End</th>
                    <th>Total Yield</th>
                    <th>Avg/Day</th>
                </tr></thead>
                <tbody>{rows}</tbody>
            </table>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_breeding(records: list[dict]):
    if not records:
        return

    rows = ""
    for r in records:
        rows += f"""<tr>
            <td>{_fmt_date(r['date_of_heat'])}</td>
            <td>{r['particular_of_heat_action']}</td>
            <td>{r['ai_done']}</td>
            <td>{r['ai_done_by']}</td>
            <td>{r['hdr_reading']}</td>
            <td>{r['treated_by']}</td>
            <td>{r['location_of_ai']}</td>
        </tr>"""

    st.markdown(f"""
    <div class="section-card">
        <div class="section-title">🧬 Breeding Details — Current Lactation</div>
        <div class="table-scroll">
            <table class="styled-table">
                <thead><tr>
                    <th>Heat Date</th>
                    <th>Heat Action</th>
                    <th>AI</th>
                    <th>AI By</th>
                    <th>HDR</th>
                    <th>Treated By</th>
                    <th>Location</th>
                </tr></thead>
                <tbody>{rows}</tbody>
            </table>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_pregnancy(preg: dict | None):
    if preg is None:
        return

    is_pregnant = preg["pregnant"] == "Y"

    if is_pregnant:
        st.markdown(f"""
        <div class="pregnancy-highlight">
            <div style="font-size:0.75rem; text-transform:uppercase; letter-spacing:0.08em; color:#558B2F; font-weight:600;">
                🤰 Pregnancy Status
            </div>
            <div style="margin:0.5rem 0;">
                {_badge(preg["pregnant"])}
                <span style="margin-left:0.5rem; color:#1B5E20; font-weight:500;">
                    {preg["months_pregnant"]} months pregnant
                </span>
            </div>
            <div class="due-date">Due: {_fmt_date(preg["due_date"])}</div>
            <div style="font-size:0.8rem; color:#689F38; margin-top:0.3rem;">
                Services per conception: {preg["service_per_conception"]}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="section-card">
            <div class="section-title">🤰 Pregnancy Status</div>
            <div class="kv-grid">
                {_kv("Pregnant", _badge("N"))}
            </div>
        </div>
        """, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# MAIN FLOW
# ──────────────────────────────────────────────────────────────

if search_clicked and tag_input.strip():
    try:
        tag_no = int(tag_input.strip())
    except ValueError:
        st.warning("Please enter a valid numeric Tag No.")
        st.stop()

    # Load workbook (cached)
    config = load_config()
    workbook = load_workbook(config)

    # Fetch all sections
    profile = fetch_cow_profile(tag_no, workbook)

    if profile is None:
        st.markdown("""
        <div class="not-found">
            <div class="emoji">🔍</div>
            <div style="font-size:1.1rem; font-weight:600; color:#2E7D32;">No records found</div>
            <div style="font-size:0.85rem; margin-top:0.25rem;">
                Check the Tag No. and try again
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.stop()

    calving = fetch_calving_details(tag_no, workbook)
    breeding = fetch_breeding_details(tag_no, workbook)
    pregnancy = fetch_pregnancy_details(tag_no, workbook)

    # Render
    render_profile(profile)
    render_pregnancy(pregnancy)
    render_calving(calving)
    render_breeding(breeding)

elif search_clicked:
    st.warning("Please enter a Tag No.")

else:
    # Landing state
    st.markdown("""
    <div style="text-align:center; padding:2.5rem 1rem; color:#7CB342;">
        <div style="font-size:3.5rem;">🐄</div>
        <div style="font-size:0.9rem; margin-top:0.5rem; color:#689F38;">
            Enter a Tag No. above to view cow records
        </div>
        <div style="font-size:0.75rem; margin-top:0.25rem; color:#AED581;">
            Try tag <strong>9999</strong> for a demo
        </div>
    </div>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
# FOOTER
# ──────────────────────────────────────────────────────────────

st.markdown("""
<div style="text-align:center; padding:1.5rem 0 1rem 0; font-size:0.7rem; color:#AED581;">
    Dairy Cow Dashboard · Data refreshes every 5 min
</div>
""", unsafe_allow_html=True)
