import streamlit as st
from config import Theme
from utils.theme import page_header, divider
from utils.scanner import WiFiScanner
from utils.components import metric_card, glass_card
from utils.charts import (
    signal_gauge, channel_distribution, frequency_pie, rssi_line,
    vendor_treemap, security_radar, risk_heatmap, signal_area
)

SCANNER = WiFiScanner()


def main():
    page_header("Wireless Analytics Dashboard", "REAL-TIME VISUAL INTELLIGENCE · INTERACTIVE PLOTLY", "📊")

    if "scan_df" not in st.session_state:
        st.session_state.scan_df = WiFiScanner.to_dataframe(SCANNER.scan(force_mock=True))

    df = st.session_state.scan_df

    if st.button("🔄 Refresh Data"):
        st.session_state.scan_df = WiFiScanner.to_dataframe(SCANNER.scan())
        st.rerun()

    divider()

    # ===== KPI CARDS =====
    strong = len(df[df["rssi"] >= -60])
    weak = len(df[df["rssi"] < -75])
    open_n = len(df[df["security"] == "OPEN"])
    secure = len(df[~df["security"].isin(["OPEN", "WEP", "WPA"])])
    avg_rssi = int(df["rssi"].mean())

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.markdown(metric_card(str(strong), "Strong Signals", "#00FF88"), unsafe_allow_html=True)
    c2.markdown(metric_card(str(weak), "Weak Signals", "#FF3B3B"), unsafe_allow_html=True)
    c3.markdown(metric_card(str(open_n), "Open Networks", "#FFB000"), unsafe_allow_html=True)
    c4.markdown(metric_card(str(secure), "Secure Networks", "#00F5FF"), unsafe_allow_html=True)
    c5.markdown(metric_card(f"{avg_rssi}", "Avg RSSI dBm", "#8A2EFF"), unsafe_allow_html=True)

    divider()

    # ===== ROW 1: GAUGE + PIE + RADAR =====
    r1c1, r1c2, r1c3 = st.columns([1, 1, 1.2])
    with r1c1:
        st.plotly_chart(signal_gauge(avg_rssi), use_container_width=True)
    with r1c2:
        st.plotly_chart(frequency_pie(df), use_container_width=True)
    with r1c3:
        st.plotly_chart(security_radar(df), use_container_width=True)

    divider()

    # ===== ROW 2: CHANNEL + RSSI LINE =====
    r2c1, r2c2 = st.columns([1.3, 1])
    with r2c1:
        st.plotly_chart(channel_distribution(df), use_container_width=True)
    with r2c2:
        st.plotly_chart(rssi_line(df), use_container_width=True)

    divider()

    # ===== ROW 3: TREEMAP + HEATMAP =====
    r3c1, r3c2 = st.columns([1, 1])
    with r3c1:
        st.plotly_chart(vendor_treemap(df), use_container_width=True)
    with r3c2:
        st.plotly_chart(risk_heatmap(df), use_container_width=True)

    divider()

    # ===== ROW 4: SIGNAL AREA =====
    st.plotly_chart(signal_area(df), use_container_width=True)

    # ===== INSIGHTS =====
    divider()
    st.markdown("### 🧠 Automated Insights")
    congested = df[df["frequency"] == "2.4 GHz"]["channel"].mode().tolist()
    insights = []
    insights.append(f"📡 **Most congested 2.4 GHz channel:** {congested[0] if congested else 'N/A'} — consider migrating to 5 GHz.")
    insights.append(f"🔒 **Open networks detected:** {open_n} — they expose traffic to passive observers.")
    insights.append(f"📶 **Strong signal count (>−60 dBm):** {strong} — ideal for stable, low-retry connections.")
    insights.append(f"🛡️ **Modern encryption (WPA2+/WPA3):** {secure}/{len(df)} networks.")
    for i in insights:
        st.markdown(f"- {i}")