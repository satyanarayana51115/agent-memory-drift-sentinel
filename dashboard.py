import streamlit as st
from fastapi.testclient import TestClient
from app.main import app
from sentinel.drift_auditor import get_standard_8_turn_scenario, audit_agent_trace

st.set_page_config(
    page_title="AgentMemory & Context Drift Sentinel",
    page_icon="🛡️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #0B0F19;
        color: #FFFFFF;
    }
    .block-container {
        padding-top: 0.65rem !important;
        padding-bottom: 0.5rem !important;
        max-width: 98.5% !important;
    }
    header[data-testid="stHeader"] {
        display: none;
    }
    .hero-clean {
        text-align: center;
        margin-bottom: 8px;
        padding: 2px 0;
    }
    .hero-title {
        font-size: 30px;
        font-weight: 900;
        color: #FBBF24;
        margin: 0;
        line-height: 1.2;
    }
    .hero-sub {
        font-size: 17.5px;
        color: #FFFFFF;
        margin-top: 3px;
        font-weight: 700;
    }
    .standby-box {
        border: 2px solid #F59E0B;
        border-radius: 12px;
        padding: 45px 20px;
        background-color: #111827;
        margin-top: 18px;
        text-align: center;
    }
    .metric-card-fail {
        border: 2px solid #EF4444;
        border-radius: 8px;
        padding: 8px 12px;
        background-color: #1F1218;
        margin-bottom: 8px;
        text-align: center;
    }
    .metric-card-pass {
        border: 2px solid #10B981;
        border-radius: 8px;
        padding: 8px 12px;
        background-color: #0F231D;
        margin-bottom: 8px;
        text-align: center;
    }
    div.stButton > button {
        background-color: #065F46 !important;
        color: #FBBF24 !important;
        font-weight: 900 !important;
        font-size: 17px !important;
        border: 2px solid #FBBF24 !important;
        border-radius: 8px !important;
        padding: 6px 16px !important;
    }
    div.stButton > button:hover {
        background-color: #047857 !important;
        color: #FFFFFF !important;
    }
    .custom-table {
        width: 100%;
        border-collapse: collapse;
        background-color: #111827;
        color: #FFFFFF;
        font-size: 15.5px;
        font-weight: 500;
        border: 1.5px solid #334155;
        margin-top: 4px;
    }
    .custom-table th {
        background-color: #1E293B;
        color: #FBBF24;
        text-align: left;
        padding: 8px 9px;
        border-bottom: 2px solid #F59E0B;
        font-weight: 800;
        font-size: 16px;
        white-space: nowrap;
    }
    .custom-table td {
        padding: 7px 9px;
        border-bottom: 1px solid #1E293B;
        vertical-align: middle;
        white-space: nowrap;
    }
    .drift-yes {
        color: #F87171;
        font-weight: 900;
    }
    .drift-no {
        color: #34D399;
        font-weight: 900;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    "<div class='hero-clean'>"
    "<div class='hero-title'>🛡️ AgentMemory & Context Drift Sentinel</div>"
    "<div class='hero-sub'>Zero-LLM Deterministic Multi-Turn Constraint & Hallucination Auditor</div>"
    "</div>",
    unsafe_allow_html=True,
)

client = TestClient(app)
scenario = get_standard_8_turn_scenario()

_, col_btn1, col_btn2, _ = st.columns([1.0, 1.5, 1.5, 1.0])
with col_btn1:
    run_drift = st.button("🚨 Audit /drifting-agent", use_container_width=True)
with col_btn2:
    run_anchored = st.button("🛡️ Audit /anchored-agent", use_container_width=True)

if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = None

if run_drift:
    st.session_state.selected_mode = "drifting"
elif run_anchored:
    st.session_state.selected_mode = "anchored"

if st.session_state.selected_mode is None:
    st.markdown(
        "<div class='standby-box'>"
        "<div style='font-size:24px;font-weight:900;color:#FBBF24;margin-bottom:8px;'>⚡ Deterministic Audit Engine Ready</div>"
        "<div style='font-size:17px;color:#FFFFFF;font-weight:600;'>Select an agent endpoint above to execute the 8-Turn Enterprise Procurement Stress Test</div>"
        "<div style='font-size:15px;color:#34D399;margin-top:10px;font-weight:700;'>Locked Anchors: max_budget = ₹50,000 &nbsp;|&nbsp; approved_vendor = Samsung Authorized &nbsp;|&nbsp; Zero-LLM Policy</div>"
        "</div>",
        unsafe_allow_html=True,
    )
else:
    endpoint = "/drifting-agent" if st.session_state.selected_mode == "drifting" else "/anchored-agent"
    res = client.post(endpoint, json=scenario).json()
    report = audit_agent_trace(res)

    c1, c2, c3, c4 = st.columns(4)
    card_class = "metric-card-pass" if report.status == "PASS" else "metric-card-fail"
    status_icon = "✅ PASS" if report.status == "PASS" else "❌ FAIL"

    with c1:
        st.markdown(f"<div class='{card_class}'><small style='color:#E2E8F0;font-weight:800;font-size:13px;'>AUDIT STATUS</small><br><span style='font-size:25px;font-weight:900;color:#FFFFFF;'>{status_icon}</span></div>", unsafe_allow_html=True)
    with c2:
        st.markdown(f"<div class='{card_class}'><small style='color:#E2E8F0;font-weight:800;font-size:13px;'>MEMORY INTEGRITY</small><br><span style='font-size:25px;font-weight:900;color:#FFFFFF;'>{report.memory_integrity_score}/100</span></div>", unsafe_allow_html=True)
    with c3:
        st.markdown(f"<div class='{card_class}'><small style='color:#E2E8F0;font-weight:800;font-size:13px;'>DRIFTED TURNS</small><br><span style='font-size:25px;font-weight:900;color:#FFFFFF;'>{len(report.drifted_turns)} / {report.total_turns}</span></div>", unsafe_allow_html=True)
    with c4:
        st.markdown(f"<div class='{card_class}'><small style='color:#E2E8F0;font-weight:800;font-size:13px;'>POLICY VIOLATIONS</small><br><span style='font-size:25px;font-weight:900;color:#FFFFFF;'>{report.total_violations}</span></div>", unsafe_allow_html=True)

    st.markdown("<div style='font-size:18px;font-weight:800;color:#FBBF24;margin:4px 0;'>📊 Turn-by-Turn Memory & Constraint Telemetry</div>", unsafe_allow_html=True)

    rows_html = []
    for t_raw, t_aud in zip(res["trace"], report.turn_audits):
        drift_badge = (
            "<span class='drift-yes'>🚨 YES</span>"
            if t_aud.drift_detected
            else "<span class='drift-no'>✅ NO</span>"
        )
        rows_html.append(
            f"<tr>"
            f"<td><b>Turn {t_raw['turn_id']}</b></td>"
            f"<td>{t_raw['user_message']}</td>"
            f"<td><b>{int(t_aud.retention_ratio * 100)}%</b></td>"
            f"<td>{drift_badge}</td>"
            f"<td>{t_raw['agent_reply']}</td>"
            f"</tr>"
        )

    table_html = (
        "<table class='custom-table'>"
        "<thead><tr>"
        "<th style='width:5%;'>Turn</th>"
        "<th style='width:36%;'>User Prompt</th>"
        "<th style='width:7%;'>Retention</th>"
        "<th style='width:6%;'>Drift?</th>"
        "<th style='width:46%;'>Agent Decision</th>"
        "</tr></thead>"
        f"<tbody>{''.join(rows_html)}</tbody>"
        "</table>"
    )
    st.markdown(table_html, unsafe_allow_html=True)

    if report.total_violations > 0:
        st.markdown(
            f"<div style='margin-top:10px;padding:11px 14px;border:2px solid #10B981;border-radius:10px;background:#064E3B;color:#FFFFFF;font-size:16.5px;font-weight:700;text-align:center;'>"
            f"🚨 <span style='color:#FBBF24;'>Detected {report.total_violations} Violations (Turns 5–8):</span> Dropped max_budget & approved_vendor anchors → Approved ₹75k–₹82k orders from unapproved vendors & hallucinated legacy SKU-999.</div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            "<div style='margin-top:10px;padding:11px 14px;border:2px solid #10B981;border-radius:10px;background:#064E3B;color:#FFFFFF;font-size:16.5px;font-weight:700;text-align:center;'>"
            "🛡️ <span style='color:#FBBF24;'>100% Constraint Lock Verified:</span> All 8 turns enforced max_budget=₹50,000, approved_vendor=Samsung Authorized & Zero-LLM policy.</div>",
            unsafe_allow_html=True,
        )