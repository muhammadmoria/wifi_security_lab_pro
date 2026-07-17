import streamlit as st
from config import Theme, AppConfig
from utils.theme import page_header, divider
from utils.components import (
    animated_counter, feature_card, glass_card, badge, glow_button_html
)

st.markdown("""
<style>
.hero-title {
    font-family:'Orbitron', sans-serif;
    font-size: 4rem;
    font-weight: 900;
    text-align:center;
    letter-spacing: 4px;
    background: linear-gradient(135deg, #00F5FF, #8A2EFF, #00FF88);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    text-shadow: 0 0 60px rgba(0,245,255,0.25);
    animation: heroGlow 4s ease-in-out infinite alternate;
}
@keyframes heroGlow {
    0% { filter: drop-shadow(0 0 12px rgba(0,245,255,0.4)); }
    100% { filter: drop-shadow(0 0 32px rgba(138,46,255,0.6)); }
}
.hero-sub {
    text-align:center; font-size:1.05rem;
    color:#8A9BB8; max-width:760px; margin: 18px auto;
    line-height:1.6;
}
.wifi-pulse {
    width:120px; height:120px; margin: 30px auto 10px auto;
    position:relative;
    display:flex; align-items:center; justify-content:center;
}
.wifi-pulse svg { width:100%; height:100%; }
.wifi-arc {
    fill:none; stroke:#00F5FF; stroke-width:3;
    stroke-linecap:round; opacity:0;
    animation: arcPulse 2.4s ease-out infinite;
}
.wifi-arc.a2 { animation-delay:0.4s; }
.wifi-arc.a3 { animation-delay:0.8s; }
.wifi-dot {
    fill:#00FF88;
    filter: drop-shadow(0 0 8px #00FF88);
    animation: dotPulse 1.6s ease-in-out infinite;
}
@keyframes arcPulse {
    0% { opacity:0; transform: scale(0.5); }
    50% { opacity:1; }
    100% { opacity:0; transform: scale(1.1); }
}
@keyframes dotPulse {
    0%,100% { opacity:0.6; }
    50% { opacity:1; }
}
</style>
""", unsafe_allow_html=True)


def main():
    # ===== HERO =====
    st.markdown("""
    <div class="wifi-pulse">
        <svg viewBox="0 0 100 100">
            <path class="wifi-arc" d="M20,55 A40,40 0 0,1 80,55" />
            <path class="wifi-arc a2" d="M30,62 A28,28 0 0,1 70,62" />
            <path class="wifi-arc a3" d="M40,68 A16,16 0 0,1 60,68" />
            <circle class="wifi-dot" cx="50" cy="74" r="4" />
        </svg>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<h1 class="hero-title">WiFi Security Lab Pro</h1>', unsafe_allow_html=True)
    st.markdown("""
    <p class="hero-sub">
        Professional cybersecurity education dashboard for wireless network
        analysis and <span style="color:#00F5FF;">defensive security awareness</span>.
        Explore simulated scans, advanced analytics, threat modeling, and a full
        learning center — built for ethical hackers, students, and network defenders.
    </p>
    """, unsafe_allow_html=True)

    # Buttons
    c1, c2, c3 = st.columns([1,1,1])
    with c2:
        st.markdown(f"""
        <div style="text-align:center; margin-top:10px;">
            {glow_button_html("⚡ Launch Scanner", "#", "#00F5FF")}
            &nbsp;&nbsp;
            {glow_button_html("📚 Open Docs", "#", "#8A2EFF")}
        </div>
        """, unsafe_allow_html=True)

    divider()

    # ===== COUNTERS =====
    st.markdown("### 📈 Live Platform Metrics")
    cols = st.columns(4)
    cols[0].markdown(animated_counter(2847, "Networks Scanned", "#00F5FF"), unsafe_allow_html=True)
    cols[1].markdown(animated_counter(7, "Security Protocols", "#8A2EFF"), unsafe_allow_html=True)
    cols[2].markdown(animated_counter(24, "Educational Modules", "#00FF88"), unsafe_allow_html=True)
    cols[3].markdown(animated_counter(12, "Interactive Charts", "#FFB000"), unsafe_allow_html=True)

    divider()

    # ===== MISSION =====
    st.markdown("### 🎯 Mission")
    cols = st.columns([1.2, 1])
    with cols[0]:
        glass_card("""
        <p style="font-size:.95rem; line-height:1.7;">
            WiFi Security Lab Pro bridges the gap between curiosity and
            competence in wireless security. It provides a <b style="color:#00F5FF;">safe,
            simulated environment</b> for learners to understand how wireless
            networks operate, how attackers think conceptually, and — most
            importantly — how to <b style="color:#00FF88;">defend</b> them.
        </p>
        <p style="font-size:.95rem; line-height:1.7; margin-top:12px;">
            Every feature is engineered around one principle:
            <b style="color:#8A2EFF;">education first</b>. No credentials are
            ever recovered, no encryption bypassed, no authentication broken.
        </p>
        """)
    with cols[1]:
        glass_card("""
        <div style="font-family:'Orbitron',sans-serif; font-size:.85rem;
                    color:#00F5FF; letter-spacing:1.5px; margin-bottom:10px;">
            WHO SHOULD USE IT
        </div>
        <ul style="font-size:.88rem; line-height:1.9; color:#8A9BB8;">
            <li>🎓 Cybersecurity students & researchers</li>
            <li>🛡️ SOC analysts & network defenders</li>
            <li>🐍 Python developers learning security</li>
            <li>🏢 IT admins hardening wireless infrastructure</li>
            <li>🔍 Ethical hacking trainees</li>
        </ul>
        """)

    divider()

    # ===== FEATURES =====
    st.markdown("### ✨ Platform Features")
    f_cols = st.columns(3)
    features = [
        ("📡", "Live Network Scanner", "Real-time detection of nearby wireless networks with full metadata — SSID, BSSID, RSSI, channel, security, and vendor.", "#00F5FF"),
        ("📊", "Advanced Analytics", "Interactive Plotly dashboards: gauges, radars, heatmaps, treemaps, and channel congestion maps.", "#8A2EFF"),
        ("⚠️", "Automated Risk Scoring", "Classifies open / low / medium / high risk networks based on publicly broadcast configuration only.", "#FFB000"),
        ("📚", "Deep Learning Center", "Comprehensive docs on 802.11 standards, channels, encryption, RSSI, hidden SSIDs, mesh networks and more.", "#00FF88"),
        ("⚡", "Attack Concept Library", "Conceptual explanations of Evil Twin, Deauth, Rogue AP, MITM, ARP/DNS spoofing — with detection & defense.", "#FF3B3B"),
        ("🛡️", "Best Practices Checklist", "Actionable hardening checklist: WPA3, firmware, WPS, segmentation, VPN, monitoring.", "#00F5FF"),
    ]
    for i, (icon, title, desc, color) in enumerate(features):
        f_cols[i % 3].markdown(feature_card(icon, title, desc, color), unsafe_allow_html=True)

    divider()

    # ===== DISCLAIMER =====
    st.markdown(f"""
    <div class="glass-card content-z" style="border-color:rgba(255,176,0,0.35);
                background:linear-gradient(145deg, rgba(255,176,0,0.06), rgba(5,8,22,0.6));">
        <div style="font-family:'Orbitron',sans-serif; color:#FFB000;
                    font-size:.85rem; letter-spacing:1.5px; margin-bottom:6px;">
            🔒 SECURITY & ETHICS COMMITMENT
        </div>
        <p style="font-size:.88rem; line-height:1.6; color:#E6F1FF;">
            WiFi Security Lab Pro will <b>never</b> recover, crack, guess,
            extract, display, or bypass Wi-Fi passwords. It surfaces only
            <b style="color:#00F5FF;">publicly broadcast</b> beacon information
            and provides educational guidance for defensive security awareness.
        </p>
    </div>
    """, unsafe_allow_html=True)