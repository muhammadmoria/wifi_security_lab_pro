import streamlit as st
from config import Theme, RISK_MATRIX, RISK_COLORS
from utils.theme import page_header, divider
from utils.scanner import WiFiScanner
from utils.components import glass_card, badge

SCANNER = WiFiScanner()


RECOMMENDATIONS = {
    "High Risk": [
        "Immediately migrate to WPA2-Personal (AES) or WPA3.",
        "Disable WPS — it is vulnerable to brute-force PIN attacks.",
        "Place the network behind a firewall; never expose internal assets.",
        "Educate users: open WiFi exposes all unencrypted traffic.",
        "Use a VPN when connecting to such networks.",
    ],
    "Medium Risk": [
        "Upgrade WPA/WEP to WPA2-PSK (AES) or WPA3.",
        "Use a strong, unique passphrase (≥16 chars).",
        "Disable WPS and UPnP on the router.",
        "Enable client isolation on guest networks.",
        "Rotate the PSK periodically.",
    ],
    "Low Risk": [
        "Consider migrating to WPA3-Personal for forward secrecy.",
        "Keep firmware updated to patch 802.11 vulnerabilities.",
        "Audit connected devices monthly.",
        "Segment IoT devices onto a dedicated VLAN.",
        "Monitor for deauthentication bursts (possible attack indicator).",
    ],
    "Secure": [
        "Maintain current posture; review annually.",
        "Continue firmware patch cadence.",
        "Audit enterprise RADIUS logs for anomalies.",
        "Validate WPA3 transition mode clients.",
        "Document configuration for incident response readiness.",
    ],
}


def main():
    page_header("Automated Risk Analysis", "CONFIGURATION-BASED CLASSIFICATION · DEFENSIVE GUIDANCE", "⚠️")

    if "scan_df" not in st.session_state:
        st.session_state.scan_df = WiFiScanner.to_dataframe(SCANNER.scan(force_mock=True))
    df = st.session_state.scan_df.copy()
    df["risk"] = df["security"].map(RISK_MATRIX).fillna("Low Risk")

    counts = df["risk"].value_counts().reindex(["High Risk","Medium Risk","Low Risk","Secure"], fill_value=0)

    # ===== RISK OVERVIEW =====
    st.markdown("### 🎯 Risk Distribution")
    cols = st.columns(4)
    for i, (level, n) in enumerate(counts.items()):
        cols[i].markdown(f"""
        <div class="glass-card content-z" style="text-align:center; border-color:{RISK_COLORS[level]}55;">
            <div style="font-family:'Orbitron'; font-size:2.4rem; color:{RISK_COLORS[level]};
                        text-shadow:0 0 20px {RISK_COLORS[level]}66;">{n}</div>
            <div style="font-size:.78rem; letter-spacing:1.5px; color:{RISK_COLORS[level]};
                        text-transform:uppercase; margin-top:4px;">{level}</div>
        </div>
        """, unsafe_allow_html=True)

    divider()

    # ===== PER-NETWORK BREAKDOWN =====
    st.markdown("### 🔍 Per-Network Risk Breakdown")
    for _, row in df.iterrows():
        risk = row["risk"]
        color = RISK_COLORS[risk]
        with st.expander(f"{'🚨' if risk=='High Risk' else '⚠️' if risk=='Medium Risk' else '✅'} {row['ssid']}  ·  {row['security']}  ·  {risk}"):
            c1, c2 = st.columns([1, 1.6])
            with c1:
                st.markdown(f"""
                <div class="glass-card content-z">
                    <div style="font-family:'Orbitron'; color:{color}; font-size:.85rem;
                                letter-spacing:1.5px; margin-bottom:10px;">CONFIGURATION SNAPSHOT</div>
                    <div style="font-size:.85rem; line-height:2; color:#E6F1FF;">
                        <b>SSID:</b> {row['ssid']}<br>
                        <b>BSSID:</b> {row['bssid']}<br>
                        <b>Band:</b> {row['frequency']} · CH {row['channel']}<br>
                        <b>Bandwidth:</b> {row['bandwidth']}<br>
                        <b>Security:</b> {row['security']}<br>
                        <b>Vendor:</b> {row['vendor']}<br>
                        <b>Risk:</b> {badge(risk, color)}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            with c2:
                recs = RECOMMENDATIONS[risk]
                st.markdown(f"""
                <div class="glass-card content-z">
                    <div style="font-family:'Orbitron'; color:{color}; font-size:.85rem;
                                letter-spacing:1.5px; margin-bottom:10px;">DEFENSIVE RECOMMENDATIONS</div>
                    <ul style="font-size:.85rem; line-height:1.7; color:#E6F1FF; padding-left:18px;">
                        {''.join(f'<li>{r}</li>' for r in recs)}
                    </ul>
                </div>
                """, unsafe_allow_html=True)

    divider()
    st.caption("ℹ Risk scoring uses only publicly broadcast configuration (security protocol & open vs. closed). No credentials are evaluated.")