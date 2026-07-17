import streamlit as st
import pandas as pd
from config import Theme, RISK_MATRIX, RISK_COLORS
from utils.theme import page_header, divider
from utils.scanner import WiFiScanner
from utils.exporter import export_dataframe
from utils.components import glass_card, badge

SCANNER = WiFiScanner(use_real=True)


def main():
    page_header("Live Network Scanner", "PUBLICLY BROADCAST WIRELESS METADATA · NO CREDENTIALS", "📡")

    # State init
    if "scan_df" not in st.session_state:
        st.session_state.scan_df = WiFiScanner.to_dataframe(SCANNER.scan(force_mock=True))
    if "pinned" not in st.session_state:
        st.session_state.pinned = set()
    if "favorites" not in st.session_state:
        st.session_state.favorites = set()

    # ===== CONTROL BAR =====
    c1, c2, c3, c4 = st.columns([1.4, 1.2, 1.2, 1])
    with c1:
        if st.button("🔄 Refresh Scan", use_container_width=True):
            st.session_state.scan_df = WiFiScanner.to_dataframe(SCANNER.scan())
            st.rerun()
    with c2:
        force_real = st.checkbox("Attempt real hardware scan (pywifi)", value=False)
    with c3:
        st.metric("Networks Detected", len(st.session_state.scan_df))
    with c4:
        st.metric("Pinned", len(st.session_state.pinned))

    if force_real:
        if st.button("⚡ Run Real Hardware Scan"):
            st.session_state.scan_df = WiFiScanner.to_dataframe(SCANNER.scan(force_mock=False))
            st.rerun()

    divider()

    # ===== FILTERS =====
    df = st.session_state.scan_df.copy()
    df["risk"] = df["security"].map(RISK_MATRIX).fillna("Low Risk")

    f1, f2, f3, f4 = st.columns(4)
    with f1:
        search = st.text_input("🔎 Search SSID / BSSID / Vendor", "")
    with f2:
        sec_filter = st.multiselect("Security", options=df["security"].unique())
    with f3:
        band_filter = st.multiselect("Band", options=df["frequency"].unique())
    with f4:
        sort_by = st.selectbox("Sort by", ["RSSI ↑", "RSSI ↓", "Signal %", "SSID A-Z", "Channel"])

    if search:
        mask = df.apply(lambda r: search.lower() in f"{r.ssid} {r.bssid} {r.vendor}".lower(), axis=1)
        df = df[mask]
    if sec_filter:
        df = df[df["security"].isin(sec_filter)]
    if band_filter:
        df = df[df["frequency"].isin(band_filter)]

    sort_map = {"RSSI ↑": ("rssi", True), "RSSI ↓": ("rssi", False),
                "Signal %": ("signal_pct", False), "SSID A-Z": ("ssid", True),
                "Channel": ("channel", True)}
    col, asc = sort_map[sort_by]
    df = df.sort_values(col, ascending=asc)

    # ===== TABLE =====
    st.markdown("### 📋 Detected Networks")
    if df.empty:
        st.info("No networks match your filters.")
        return

    # Render as styled cards instead of plain table
    for idx, row in df.iterrows():
        risk_color = RISK_COLORS.get(row["risk"], "#00F5FF")
        is_pinned = idx in st.session_state.pinned
        is_fav = idx in st.session_state.favorites

        with st.container():
            cols = st.columns([5, 1.3, 1, 1, 1.3, 0.8, 0.8])
            with cols[0]:
                st.markdown(f"""
                <div class="glass-card content-z" style="padding:14px 18px;">
                    <div style="display:flex; align-items:center; gap:10px;">
                        <span style="font-size:1.3rem;">{'📶' if row['signal_pct']>60 else '📡'}</span>
                        <div>
                            <div style="font-family:'Orbitron',sans-serif; font-size:1rem;
                                        color:#00F5FF;">{row['ssid']}</div>
                            <div style="font-size:.72rem; color:#8A9BB8;">
                                {row['bssid']} · {row['vendor']}
                            </div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            with cols[1]:
                st.markdown(f"""
                <div class="glass-card content-z" style="padding:14px; text-align:center;">
                    <div style="font-family:'Orbitron'; font-size:1.1rem; color:{' #00FF88' if row['rssi']>-60 else '#FFB000' if row['rssi']>-75 else '#FF3B3B'};">
                        {row['rssi']} dBm
                    </div>
                    <div style="font-size:.65rem; color:#8A9BB8; letter-spacing:1px;">RSSI</div>
                </div>
                """, unsafe_allow_html=True)
            with cols[2]:
                st.markdown(f"""
                <div class="glass-card content-z" style="padding:14px; text-align:center;">
                    <div style="font-family:'Orbitron'; font-size:1rem; color:#8A2EFF;">{row['signal_pct']}%</div>
                    <div style="font-size:.65rem; color:#8A9BB8;">SIGNAL</div>
                </div>
                """, unsafe_allow_html=True)
            with cols[3]:
                st.markdown(f"""
                <div class="glass-card content-z" style="padding:14px; text-align:center;">
                    <div style="font-family:'Orbitron'; font-size:.9rem; color:#00F5FF;">CH {row['channel']}</div>
                    <div style="font-size:.65rem; color:#8A9BB8;">{row['frequency']}</div>
                </div>
                """, unsafe_allow_html=True)
            with cols[4]:
                st.markdown(f"""
                <div class="glass-card content-z" style="padding:14px; text-align:center;">
                    <div style="font-family:'Orbitron'; font-size:.78rem; color:#00FF88;">{row['security']}</div>
                    <div style="margin-top:4px;">{badge(row['risk'], risk_color)}</div>
                </div>
                """, unsafe_allow_html=True)
            with cols[5]:
                if st.button("📌" if not is_pinned else "📍", key=f"pin_{idx}",
                             help="Pin network"):
                    if is_pinned: st.session_state.pinned.discard(idx)
                    else: st.session_state.pinned.add(idx)
                    st.rerun()
            with cols[6]:
                if st.button("🤍" if not is_fav else "❤️", key=f"fav_{idx}",
                             help="Favorite"):
                    if is_fav: st.session_state.favorites.discard(idx)
                    else: st.session_state.favorites.add(idx)
                    st.rerun()

    divider()

    # ===== EXPORT =====
    st.markdown("### 📤 Export Detected Networks")
    e1, e2, e3 = st.columns(3)
    with e1:
        st.download_button("⬇ CSV", export_dataframe(df, "csv"),
                           file_name="wifi_scan.csv", mime="text/csv",
                           use_container_width=True)
    with e2:
        st.download_button("⬇ JSON", export_dataframe(df, "json"),
                           file_name="wifi_scan.json", mime="application/json",
                           use_container_width=True)
    with e3:
        st.download_button("⬇ Markdown", export_dataframe(df, "md"),
                           file_name="wifi_scan.md", mime="text/markdown",
                           use_container_width=True)

    st.caption("🔒 Only public beacon metadata is exported. No passwords, handshakes, or credentials are ever captured.") 