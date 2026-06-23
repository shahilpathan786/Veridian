"""
Veridian — AI Business Intelligence Dossier
=============================================
A Streamlit front end for the multi-agent business analysis pipeline
(CompetitorAgent, MarketAgent, SWOTAgent, StrategyAgent, ReportAgent).

Run with:
    streamlit run streamlit_app.py
"""

import html
import json
import os
import sys
import time
from datetime import datetime

import streamlit as st

# --------------------------------------------------------------------------
# Make the project's package root importable regardless of where
# `streamlit run` is invoked from. This file lives at backend/app/app.py;
# the `app` package itself lives at backend/app/, so `backend/` (its
# parent) needs to be on sys.path for `import app.xxx` to resolve.
# --------------------------------------------------------------------------
_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_ROOT = os.path.dirname(_THIS_DIR)
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)

# --------------------------------------------------------------------------
# Page config
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="Veridian — AI Business Intelligence",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------------------
# Backend wiring — import the user's real pipeline. Falls back to a demo
# mode with sample data if the modules aren't importable, so the UI can
# always be previewed.
# --------------------------------------------------------------------------
BACKEND_AVAILABLE = True
BACKEND_ERROR = None

try:
    from app.tools.scrape_tool import scrape_url
    from app.agents.market_agent import MarketAgent
    from app.agents.competitor_agent import CompetitorAgent
    from app.llm import llm
    from app.agents.SWOT_agent import SWOTAgent
    from app.agents.strategy_agent import StrategyAgent
    from app.agents.report_agent import ReportAgent
    from app.workflow.analyze import analyze_business
except Exception as exc:  # noqa: BLE001 - surfaced to the UI on purpose
    BACKEND_AVAILABLE = False
    BACKEND_ERROR = str(exc)

SECTION_KEYS = [
    ("competitors", "A", "🧭", "Competitive Landscape", "Direct & indirect competitors, positioning and market share."),
    ("market_research", "B", "📈", "Market Research", "Demand signals, market size, trends and target segments."),
    ("swot", "C", "🧩", "SWOT Synthesis", "Strengths, weaknesses, opportunities and threats."),
    ("strategy", "D", "🎯", "Strategic Recommendations", "Recommended positioning, go-to-market and growth levers."),
    ("report", "E", "📄", "Executive Report", "The compiled narrative summary of the full engagement."),
]

if BACKEND_AVAILABLE:

    @st.cache_resource(show_spinner=False)
    def get_agents():
        competitor_agent = CompetitorAgent(llm=llm, web_search=scrape_url)
        market_agent = MarketAgent(llm=llm, web_search=scrape_url)
        swot_agent = SWOTAgent(llm)
        strategy_agent = StrategyAgent(llm)
        report_agent = ReportAgent(llm)
        return competitor_agent, market_agent, swot_agent, strategy_agent, report_agent


def get_mock_result(idea: str) -> dict:
    """Sample data so the interface can be previewed without live agents."""
    return {
        "competitors": [
            {
                "name": "Northwind Analytics",
                "positioning": "Enterprise-grade BI with heavy IT overhead.",
                "strengths": ["Established brand", "Deep integrations"],
                "weaknesses": ["Slow onboarding", "High price point"],
            },
            {
                "name": "Clearview Insights",
                "positioning": "Self-serve dashboards for SMB teams.",
                "strengths": ["Cheap", "Fast setup"],
                "weaknesses": ["Shallow analysis", "No AI synthesis"],
            },
        ],
        "market_research": {
            "market_size": "$4.2B TAM, growing 18% YoY",
            "target_segments": ["Seed-to-Series B founders", "Boutique consultancies"],
            "key_trend": "Buyers want synthesis, not just dashboards — they want a verdict.",
        },
        "swot": {
            "strengths": ["AI-native workflow", "Multi-agent depth", "Fast iteration speed"],
            "weaknesses": ["No brand recognition yet", "Small team"],
            "opportunities": ["Underserved solo-founder segment", "API-first distribution"],
            "threats": ["Incumbents shipping AI copilots", "Commoditization of LLM wrappers"],
        },
        "strategy": {
            "positioning": "The AI analyst that gives you a verdict, not just a dashboard.",
            "recommended_moves": [
                "Lead with the report, not the tool — sell the output.",
                "Price per analysis, not per seat, to undercut enterprise BI.",
                "Ship a public benchmark of analysis quality to build trust.",
            ],
        },
        "report": (
            f"## Executive Summary\n\n"
            f"**{idea}** enters a market that is large, growing, and "
            f"underserved at the synthesis layer. Incumbents provide data; "
            f"almost no one provides a verdict.\n\n"
            f"### Recommendation\n\n"
            f"Position as the AI analyst that compresses weeks of research "
            f"into a single, defensible recommendation. Price against "
            f"analyst hours, not against dashboard seats.\n\n"
            f"*This is sample output — run a live scan to replace it.*"
        ),
    }


# --------------------------------------------------------------------------
# Styling — "confidential intelligence dossier" dark theme
# --------------------------------------------------------------------------
def inject_css():
    st.markdown(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <style>
        :root{
            --bg:#0A0D12;
            --bg-panel:#11161F;
            --bg-panel-alt:#161C28;
            --border:#242C3B;
            --border-soft:#1B212D;
            --gold:#C9A646;
            --gold-bright:#E8C468;
            --teal:#34D1A6;
            --red:#E2584A;
            --text:#ECE8DE;
            --text-muted:#8C93A3;
            --mono:'JetBrains Mono', monospace;
            --display:'Space Grotesk', sans-serif;
        }

        html, body, [class*="css"]{ font-family: var(--display); }

        .stApp{
            background-color: var(--bg);
            background-image:
                radial-gradient(circle at 12% 0%, rgba(201,166,70,0.07), transparent 38%),
                linear-gradient(rgba(201,166,70,0.035) 1px, transparent 1px),
                linear-gradient(90deg, rgba(201,166,70,0.035) 1px, transparent 1px);
            background-size: auto, 44px 44px, 44px 44px;
            background-position: 0 0, -1px -1px, -1px -1px;
        }

        [data-testid="stHeader"]{ background: transparent; }
        [data-testid="stToolbar"]{ right: 1rem; }
        #MainMenu, footer { visibility: hidden; }

        .block-container{ padding-top: 2.2rem; max-width: 1180px; }

        /* ---------- Sidebar ---------- */
        [data-testid="stSidebar"]{
            background: linear-gradient(180deg, #0D1118 0%, #0A0D12 100%);
            border-right: 1px solid var(--border-soft);
        }
        [data-testid="stSidebar"] .block-container{ padding-top: 2rem; }

        .sidebar-title{
            font-family: var(--display);
            font-weight: 700;
            font-size: 1.05rem;
            color: var(--text);
            margin: 2px 0 14px 0;
        }

        [data-testid="stSidebar"] [data-testid="stTextArea"] textarea{
            background: var(--bg-panel) !important;
            border: 1px solid var(--border) !important;
            color: var(--text) !important;
            font-family: var(--mono) !important;
            font-size: 0.85rem !important;
            border-radius: 4px !important;
        }
        [data-testid="stSidebar"] [data-testid="stTextArea"] textarea:focus{
            border-color: var(--gold) !important;
            box-shadow: 0 0 0 1px var(--gold) !important;
        }

        .stButton button[kind="primary"]{
            background: linear-gradient(135deg, var(--gold) 0%, #9C7B22 100%) !important;
            color: #15110A !important;
            border: none !important;
            font-family: var(--mono) !important;
            font-weight: 700 !important;
            letter-spacing: 0.06em;
            border-radius: 4px !important;
            padding: 0.6rem 1rem !important;
            transition: box-shadow 0.25s ease, transform 0.15s ease;
        }
        .stButton button[kind="primary"]:hover{
            box-shadow: 0 0 22px rgba(201,166,70,0.45);
            transform: translateY(-1px);
        }
        .stButton button[kind="secondary"]{
            background: var(--bg-panel) !important;
            color: var(--text) !important;
            border: 1px solid var(--border) !important;
            border-radius: 4px !important;
            font-family: var(--mono) !important;
        }

        [data-testid="stCheckbox"] label p{ color: var(--text-muted) !important; font-size: 0.82rem; }

        /* ---------- Typography helpers ---------- */
        .eyebrow{
            font-family: var(--mono);
            font-size: 0.7rem;
            letter-spacing: 0.18em;
            color: var(--gold);
            text-transform: uppercase;
            margin-bottom: 6px;
        }

        /* ---------- Hero ---------- */
        .hero{ position: relative; padding: 6px 0 22px 0; border-bottom: 1px solid var(--border-soft); margin-bottom: 28px; }
        .hero-title{
            font-family: var(--display);
            font-weight: 700;
            font-size: 2.6rem;
            color: var(--text);
            margin: 4px 0 8px 0;
            letter-spacing: -0.01em;
        }
        .hero-title span{ color: var(--gold); }
        .hero-subtitle{ color: var(--text-muted); font-size: 0.98rem; max-width: 620px; line-height: 1.5; }
        .hero-stamp{
            position: absolute; top: 4px; right: 4px;
            font-family: var(--mono); font-size: 0.62rem; letter-spacing: 0.12em;
            color: var(--red); border: 1px solid var(--red); border-radius: 50%;
            width: 92px; height: 92px; display: flex; align-items: center; justify-content: center;
            text-align: center; transform: rotate(8deg); opacity: 0.65; padding: 6px;
            text-transform: uppercase;
        }
        .scan-rule{
            height: 2px; margin-top: 18px; border-radius: 2px;
            background: linear-gradient(90deg, var(--gold) 0%, transparent 18%, transparent 82%, var(--teal) 100%);
            background-size: 200% 100%;
            animation: scan 5s linear infinite;
        }
        @keyframes scan{ 0%{ background-position: 0% 0; } 100%{ background-position: -200% 0; } }

        /* ---------- Metric cards ---------- */
        .metric-card{
            background: var(--bg-panel);
            border: 1px solid var(--border);
            border-radius: 6px;
            padding: 14px 16px;
            height: 100%;
        }
        .metric-label{ font-family: var(--mono); font-size: 0.66rem; letter-spacing: 0.1em; color: var(--text-muted); text-transform: uppercase; }
        .metric-value{ font-family: var(--display); font-size: 1.5rem; font-weight: 700; color: var(--text); margin-top: 4px; }
        .metric-value.gold{ color: var(--gold-bright); }
        .metric-value.teal{ color: var(--teal); }

        /* ---------- Tabs ---------- */
        .stTabs [data-baseweb="tab-list"]{ gap: 4px; border-bottom: 1px solid var(--border-soft); }
        .stTabs [data-baseweb="tab"]{
            font-family: var(--mono); font-size: 0.78rem; letter-spacing: 0.05em;
            color: var(--text-muted); padding: 10px 16px; text-transform: uppercase;
        }
        .stTabs [aria-selected="true"]{ color: var(--gold-bright) !important; border-bottom: 2px solid var(--gold) !important; }

        /* ---------- Exhibit headers ---------- */
        .exhibit-meta{ display: flex; align-items: center; gap: 10px; margin-bottom: 4px; }
        .exhibit-no{ font-family: var(--mono); font-size: 0.7rem; letter-spacing: 0.14em; color: var(--gold); text-transform: uppercase; }
        .status-badge{
            font-family: var(--mono); font-size: 0.62rem; letter-spacing: 0.1em;
            padding: 2px 8px; border-radius: 20px; text-transform: uppercase;
        }
        .status-complete{ background: rgba(52,209,166,0.12); color: var(--teal); border: 1px solid rgba(52,209,166,0.35); }
        .status-pending{ background: rgba(140,147,163,0.1); color: var(--text-muted); border: 1px solid var(--border); }
        .exhibit-title{ font-family: var(--display); font-weight: 700; font-size: 1.3rem; color: var(--text); margin: 2px 0 2px 0; }
        .exhibit-subtitle{ color: var(--text-muted); font-size: 0.85rem; margin-bottom: 14px; }

        /* ---------- Panels (bordered containers) ---------- */
        [data-testid="stVerticalBlockBorderWrapper"]{
            background: var(--bg-panel) !important;
            border: 1px solid var(--border) !important;
            border-radius: 6px !important;
        }
        [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stVerticalBlockBorderWrapper"]{
            background: var(--bg-panel-alt) !important;
        }

        .field-row{ display: flex; gap: 10px; padding: 5px 0; border-bottom: 1px dashed var(--border-soft); font-size: 0.88rem; }
        .field-label{ font-family: var(--mono); color: var(--gold); min-width: 160px; text-transform: uppercase; font-size: 0.7rem; letter-spacing: 0.04em; padding-top: 2px; }
        .field-value{ color: var(--text); line-height: 1.5; }
        .bullet-row{ color: var(--text); padding: 3px 0; line-height: 1.5; font-size: 0.9rem; }
        .list-marker{ font-family: var(--mono); color: var(--teal); font-size: 0.72rem; letter-spacing: 0.08em; margin-top: 10px; }
        .empty-state{ color: var(--text-muted); font-family: var(--mono); font-size: 0.82rem; text-align: center; padding: 26px 10px; }

        /* Markdown content rendered inside panels (LLM text output) */
        [data-testid="stVerticalBlockBorderWrapper"] .stMarkdown h1,
        [data-testid="stVerticalBlockBorderWrapper"] .stMarkdown h2,
        [data-testid="stVerticalBlockBorderWrapper"] .stMarkdown h3{
            font-family: var(--display); color: var(--gold-bright); font-weight: 600;
        }
        [data-testid="stVerticalBlockBorderWrapper"] .stMarkdown p,
        [data-testid="stVerticalBlockBorderWrapper"] .stMarkdown li{
            color: var(--text); line-height: 1.65; font-size: 0.92rem;
        }

        /* ---------- Alerts ---------- */
        [data-testid="stAlert"]{ background: var(--bg-panel); border: 1px solid var(--border); border-radius: 6px; }

        /* ---------- Download buttons ---------- */
        [data-testid="stDownloadButton"] button{
            background: transparent !important; color: var(--teal) !important;
            border: 1px solid rgba(52,209,166,0.4) !important; font-family: var(--mono) !important;
            font-size: 0.74rem !important; letter-spacing: 0.05em; border-radius: 4px !important;
        }
        [data-testid="stDownloadButton"] button:hover{ background: rgba(52,209,166,0.08) !important; }

        /* ---------- Footer ---------- */
        .app-footer{
            margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--border-soft);
            font-family: var(--mono); font-size: 0.7rem; color: var(--text-muted); letter-spacing: 0.03em;
        }

        ::-webkit-scrollbar{ width: 10px; height: 10px; }
        ::-webkit-scrollbar-track{ background: var(--bg); }
        ::-webkit-scrollbar-thumb{ background: var(--border); border-radius: 6px; }
        ::-webkit-scrollbar-thumb:hover{ background: var(--gold); }
        </style>
        """,
        unsafe_allow_html=True,
    )


# --------------------------------------------------------------------------
# Rendering helpers
# --------------------------------------------------------------------------
def render_value(value, level=0):
    indent = level * 16
    if isinstance(value, dict):
        for k, v in value.items():
            label = html.escape(str(k).replace("_", " ").title())
            if isinstance(v, (dict, list)) and v:
                st.markdown(
                    f'<div class="field-label" style="margin-left:{indent}px; margin-top:8px;">{label}</div>',
                    unsafe_allow_html=True,
                )
                render_value(v, level + 1)
            else:
                val = html.escape(str(v)) if v not in (None, "") else "—"
                st.markdown(
                    f'<div class="field-row" style="margin-left:{indent}px;">'
                    f'<span class="field-label">{label}</span>'
                    f'<span class="field-value">{val}</span></div>',
                    unsafe_allow_html=True,
                )
    elif isinstance(value, list):
        for i, item in enumerate(value):
            if isinstance(item, (dict, list)):
                st.markdown(
                    f'<div class="list-marker" style="margin-left:{indent}px;">ITEM {i + 1:02d}</div>',
                    unsafe_allow_html=True,
                )
                render_value(item, level + 1)
            else:
                st.markdown(
                    f'<div class="bullet-row" style="margin-left:{indent}px;">— {html.escape(str(item))}</div>',
                    unsafe_allow_html=True,
                )
    elif value in (None, ""):
        st.markdown('<div class="empty-state">No data returned for this field.</div>', unsafe_allow_html=True)
    else:
        st.markdown(str(value))


def is_empty(data) -> bool:
    return data is None or data == "" or data == [] or data == {}


def stringify_for_export(data, level=0) -> str:
    pad = "  " * level
    if isinstance(data, str):
        return data
    if isinstance(data, dict):
        lines = []
        for k, v in data.items():
            label = str(k).replace("_", " ").title()
            if isinstance(v, (dict, list)):
                lines.append(f"{pad}**{label}:**")
                lines.append(stringify_for_export(v, level + 1))
            else:
                lines.append(f"{pad}- **{label}:** {v}")
        return "\n".join(lines)
    if isinstance(data, list):
        lines = []
        for item in data:
            if isinstance(item, (dict, list)):
                lines.append(stringify_for_export(item, level + 1))
                lines.append("")
            else:
                lines.append(f"{pad}- {item}")
        return "\n".join(lines)
    return str(data)


def render_section(exhibit_no, icon, title, subtitle, data):
    status = "PENDING" if is_empty(data) else "COMPLETE"
    badge_class = "status-pending" if status == "PENDING" else "status-complete"
    st.markdown(
        f"""
        <div class="exhibit-meta">
            <span class="exhibit-no">EXHIBIT {exhibit_no}</span>
            <span class="status-badge {badge_class}">{status}</span>
        </div>
        <div class="exhibit-title">{icon} {html.escape(title)}</div>
        <div class="exhibit-subtitle">{html.escape(subtitle)}</div>
        """,
        unsafe_allow_html=True,
    )
    with st.container(border=True):
        if is_empty(data):
            st.markdown(
                '<div class="empty-state">No data yet — submit a business idea in the sidebar '
                "and run a scan to populate this exhibit.</div>",
                unsafe_allow_html=True,
            )
        elif isinstance(data, str):
            st.markdown(data)
        else:
            render_value(data)

    if not is_empty(data):
        try:
            payload = json.dumps(data, indent=2, default=str)
        except TypeError:
            payload = str(data)
        st.download_button(
            "Export exhibit (.json)",
            data=payload,
            file_name=f"exhibit_{exhibit_no.lower()}_{title.lower().replace(' ', '_')}.json",
            mime="application/json",
            key=f"dl_{exhibit_no}",
        )


# --------------------------------------------------------------------------
# Session state
# --------------------------------------------------------------------------
for key, default in [("result", None), ("idea", ""), ("generated_at", None), ("error", None)]:
    if key not in st.session_state:
        st.session_state[key] = default

inject_css()

# --------------------------------------------------------------------------
# Sidebar — case intake
# --------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="eyebrow">New Case File</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-title">Submit a Business Idea</div>', unsafe_allow_html=True)

    business_idea = st.text_area(
        "Business idea",
        value="AI-powered business analysis platform",
        height=110,
        label_visibility="collapsed",
        key="business_idea_input",
    )

    if not BACKEND_AVAILABLE:
        st.warning(
            f"Live agent modules not found. Running in **demo mode** with sample data so you "
            f"can preview the interface.\n\n`{BACKEND_ERROR}`"
        )
        demo_mode = True
    else:
        demo_mode = st.checkbox("Preview with demo data", value=False, key="demo_mode_checkbox")

    run_clicked = st.button(
        "Run Intelligence Scan", type="primary", use_container_width=True, key="run_scan_button"
    )

    st.markdown("---")
    st.markdown('<div class="eyebrow">Pipeline</div>', unsafe_allow_html=True)
    for key, code, icon, title, _ in SECTION_KEYS:
        done = st.session_state.result is not None and not is_empty(st.session_state.result.get(key))
        dot = "🟢" if done else "⚪"
        st.markdown(
            f'<div style="font-family:var(--mono); font-size:0.78rem; color:var(--text-muted); padding:3px 0;">'
            f"{dot} {icon} {title}</div>",
            unsafe_allow_html=True,
        )

    if st.session_state.generated_at:
        st.markdown("---")
        st.markdown(
            f'<div style="font-family:var(--mono); font-size:0.68rem; color:var(--text-muted);">'
            f'LAST RUN<br>{st.session_state.generated_at.strftime("%Y-%m-%d %H:%M:%S")}</div>',
            unsafe_allow_html=True,
        )

# --------------------------------------------------------------------------
# Run analysis
# --------------------------------------------------------------------------
if run_clicked:
    if not business_idea.strip():
        st.sidebar.error("Enter a business idea before running the scan.")
    else:
        st.session_state.error = None
        with st.spinner(
            "Running multi-agent pipeline — competitor intel, market research, "
            "SWOT synthesis, strategy formation & report compilation…"
        ):
            try:
                if demo_mode:
                    time.sleep(1.1)
                    result = get_mock_result(business_idea)
                else:
                    competitor_agent, market_agent, swot_agent, strategy_agent, report_agent = get_agents()
                    result = analyze_business(
                        business_idea=business_idea,
                        competitor_agent=competitor_agent,
                        market_agent=market_agent,
                        swot_agent=swot_agent,
                        strategy_agent=strategy_agent,
                        report_agent=report_agent,
                    )
                st.session_state.result = result
                st.session_state.idea = business_idea
                st.session_state.generated_at = datetime.now()
            except Exception as exc:  # noqa: BLE001
                st.session_state.error = str(exc)

# --------------------------------------------------------------------------
# Hero
# --------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="hero-stamp">VERIFIED<br>AI ANALYST</div>
        <div class="eyebrow">Confidential — Strategic Intelligence Briefing</div>
        <div class="hero-title">Veridian<span>.</span></div>
        <div class="hero-subtitle">
            A multi-agent dossier on competitive landscape, market position, SWOT and
            growth strategy — compiled by CompetitorAgent, MarketAgent, SWOTAgent,
            StrategyAgent and ReportAgent.
        </div>
        <div class="scan-rule"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# Incident report (errors)
# --------------------------------------------------------------------------
if st.session_state.error:
    with st.container(border=True):
        st.markdown(
            '<div class="exhibit-no" style="color:var(--red);">INCIDENT REPORT</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div style="font-family:var(--mono); font-size:0.82rem; color:var(--text); '
            f'margin-top:6px;">The pipeline raised an exception while running the scan:</div>',
            unsafe_allow_html=True,
        )
        st.code(st.session_state.error, language="text")

# --------------------------------------------------------------------------
# Overview + Tabs
# --------------------------------------------------------------------------
result = st.session_state.result

overview_tab, tab_a, tab_b, tab_c, tab_d, tab_e = st.tabs(
    ["Overview"] + [f"{code} · {title}" for _, code, _, title, _ in SECTION_KEYS]
)

with overview_tab:
    if result is None:
        st.markdown(
            '<div class="empty-state" style="padding:60px 10px;">'
            "📂 No dossier on file yet.<br><br>Submit a business idea in the sidebar and run "
            "an intelligence scan to populate the case file.</div>",
            unsafe_allow_html=True,
        )
    else:
        completed = sum(1 for k, _, _, _, _ in SECTION_KEYS if not is_empty(result.get(k)))
        c1, c2, c3, c4 = st.columns(4)
        for col, label, value, cls in [
            (c1, "Subject", st.session_state.idea[:28] + ("…" if len(st.session_state.idea) > 28 else ""), ""),
            (c2, "Sections Complete", f"{completed} / {len(SECTION_KEYS)}", "teal"),
            (c3, "Agents Deployed", "5", "gold"),
            (c4, "Generated", st.session_state.generated_at.strftime("%H:%M:%S") if st.session_state.generated_at else "—", ""),
        ]:
            with col:
                st.markdown(
                    f'<div class="metric-card"><div class="metric-label">{label}</div>'
                    f'<div class="metric-value {cls}">{html.escape(str(value))}</div></div>',
                    unsafe_allow_html=True,
                )

        st.markdown("<div style='height:22px'></div>", unsafe_allow_html=True)
        st.markdown('<div class="eyebrow">Case Summary</div>', unsafe_allow_html=True)

        full_md = [f"# Business Intelligence Dossier", f"**Subject:** {st.session_state.idea}"]
        if st.session_state.generated_at:
            full_md.append(f"**Generated:** {st.session_state.generated_at.strftime('%Y-%m-%d %H:%M:%S')}")
        full_md.append("\n---\n")
        for key, code, icon, title, _ in SECTION_KEYS:
            full_md.append(f"## Exhibit {code} — {title}\n")
            full_md.append(stringify_for_export(result.get(key)) or "_No data._")
            full_md.append("\n---\n")

        st.download_button(
            "Export full dossier (.md)",
            data="\n".join(full_md),
            file_name="business_intelligence_dossier.md",
            mime="text/markdown",
        )

        for key, code, icon, title, subtitle in SECTION_KEYS:
            data = result.get(key)
            with st.container(border=True):
                st.markdown(
                    f'<div class="exhibit-meta"><span class="exhibit-no">EXHIBIT {code}</span>'
                    f'<span class="status-badge {"status-pending" if is_empty(data) else "status-complete"}">'
                    f'{"PENDING" if is_empty(data) else "COMPLETE"}</span></div>'
                    f'<div class="exhibit-title" style="font-size:1.05rem;">{icon} {html.escape(title)}</div>',
                    unsafe_allow_html=True,
                )
                preview = stringify_for_export(data) if not is_empty(data) else "No data yet."
                preview = preview[:240] + ("…" if len(preview) > 240 else "")
                st.markdown(
                    f'<div style="color:var(--text-muted); font-size:0.85rem; margin-top:6px;">{html.escape(preview)}</div>',
                    unsafe_allow_html=True,
                )

for tab, (key, code, icon, title, subtitle) in zip([tab_a, tab_b, tab_c, tab_d, tab_e], SECTION_KEYS):
    with tab:
        data = result.get(key) if result else None
        render_section(code, icon, title, subtitle, data)

# --------------------------------------------------------------------------
# Footer
# --------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="app-footer">
        VERIDIAN INTELLIGENCE · MULTI-AGENT PIPELINE · COMPETITORAGENT → MARKETAGENT → SWOTAGENT → STRATEGYAGENT → REPORTAGENT
        {' · DEMO MODE' if (not BACKEND_AVAILABLE or demo_mode) else ''}
    </div>
    """,
    unsafe_allow_html=True,
)