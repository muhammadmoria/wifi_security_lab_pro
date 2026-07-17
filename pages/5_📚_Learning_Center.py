import streamlit as st
from utils.theme import page_header, divider
from utils.components import glass_card, badge


CONTENT = {
    "📡 WiFi Basics": {
        "icon": "📡",
        "items": [
            ("SSID", "Service Set Identifier. The human-readable name broadcast by an AP. Up to 32 chars. Can be hidden (not actually secure — clients still probe for it)."),
            ("BSSID", "Basic Service Set Identifier. The MAC address of the AP's wireless interface. Unique per AP. Used by clients to associate."),
            ("MAC Address", "48-bit hardware identifier (e.g. 00:1A:2B:3C:4D:5E). First 3 octets (OUI) identify the vendor. Can be spoofed by software."),
            ("Beacon Frames", "APs broadcast beacons ~10×/second announcing SSID, capabilities, security, channel. Clients listen to discover networks."),
            ("Probe Requests", "Clients actively probe for known SSIDs. Reveals saved network history — a privacy concern mitigated by MAC randomization."),
        ]
    },
    "📶 Frequency Bands": {
        "icon": "📶",
        "items": [
            ("2.4 GHz", "Longer range, better wall penetration, only 3 non-overlapping channels (1, 6, 11). Crowded — microwaves, Bluetooth, baby monitors interfere."),
            ("5 GHz", "Shorter range, less interference, 23+ non-overlapping channels, higher throughput. Preferred for dense environments."),
            ("6 GHz", "Newest band (Wi-Fi 6E/7). 1200 MHz of fresh spectrum, 59 channels. Lowest congestion; requires Wi-Fi 6E+ clients."),
            ("Channel Width", "Wider channels = more throughput but more interference. 20/40/80/160/320 MHz. Use 20 MHz on 2.4 GHz to reduce congestion."),
        ]
    },
    "🔐 Encryption & Security": {
        "icon": "🔐",
        "items": [
            ("WEP", "Wired Equivalent Privacy (1997). RC4 stream cipher with 40/104-bit key. <b style='color:#FF3B3B;'>Cryptographically broken</b> — crackable in minutes. Never use."),
            ("WPA", "Wi-Fi Protected Access (2003). Stopgap using TKIP. Vulnerable to TKIP MIC attacks. Deprecated."),
            ("WPA2-PSK", "AES-CCMP. Industry standard since 2004. PSK shared across clients. Vulnerable to offline brute-force if handshake captured. Use a 16+ char passphrase."),
            ("WPA2-Enterprise", "802.1X + EAP + RADIUS. Per-user credentials. Eliminates shared-PSK risk. Best for organizations."),
            ("WPA3-Personal", "Replaces PSK with SAE (Simultaneous Authentication of Equals). Resistant to offline dictionary attacks. Forward secrecy."),
            ("WPA3-Enterprise", "192-bit security suite aligned with CNSA. Mandatory for sensitive gov/commercial deployments."),
            ("Transition Mode", "WPA2/WPA3 mixed networks. Clients without WPA3 fall back to WPA2 — downgrade attacks are a concern. Migrate clients aggressively."),
        ]
    },
    "📐 802.11 Standards": {
        "icon": "📐",
        "items": [
            ("802.11n (Wi-Fi 4)", "2009. MIMO, 2.4/5 GHz, up to 600 Mbps. First to use multiple antennas."),
            ("802.11ac (Wi-Fi 5)", "2013. 5 GHz only, MU-MIMO, up to 3.5 Gbps. Beamforming standard."),
            ("802.11ax (Wi-Fi 6/6E)", "2019. OFDMA, BSS coloring, target wake time. 4× capacity in dense areas. 6E adds 6 GHz."),
            ("802.11be (Wi-Fi 7)", "2024. 320 MHz channels, 4K-QAM, MLO. Up to 46 Gbps. Ultra-low latency."),
        ]
    },
    "📊 Signal Metrics": {
        "icon": "📊",
        "items": [
            ("RSSI", "Received Signal Strength Indicator. Negative dBm value. Closer to 0 = stronger. −30 to −50 = excellent; −80 to −90 = unusable."),
            ("SNR", "Signal-to-Noise Ratio. RSSI minus noise floor. >25 dB = good; <10 dB = unreliable."),
            ("Noise Floor", "Background RF energy. Typically −90 to −100 dBm. Lower is better."),
            ("Signal %", "Vendor-derived 0-100% quality score. Approximation of usable throughput."),
        ]
    },
    "🌐 Network Topologies": {
        "icon": "🌐",
        "items": [
            ("Hidden SSID", "AP omits SSID from beacons. Clients must know it. <b style='color:#FFB000;'>Not a security control</b> — easily discovered via probe responses."),
            ("Captive Portal", "Web page intercepting HTTP requests until user authenticates/accepts terms. Common in hotels/cafes. Often HTTP — vulnerable to downgrade."),
            ("Enterprise WiFi", "802.1X + RADIUS. Per-user auth via EAP-TLS, PEAP, EAP-TTLS. Requires certificate management."),
            ("Guest Networks", "Isolated VLAN for visitors. Client isolation prevents guest-to-guest traffic. Should never reach internal subnets."),
            ("Mesh Networks", "Multiple APs (mesh nodes) relay traffic wirelessly. Self-healing. Used in large campuses, smart cities, Meraki/Ubiquiti deployments."),
        ]
    },
}


def main():
    page_header("Learning Center", "COMPREHENSIVE WIRELESS SECURITY KNOWLEDGE BASE", "📚")

    st.markdown("""
    <div class="glass-card content-z" style="margin-bottom:20px;">
        <p style="font-size:.9rem; line-height:1.6;">
            Welcome to the WiFi Security Lab Pro knowledge base. Each module below
            explains a core concept of wireless networking and security — designed
            for students, defenders, and ethical hacking trainees.
        </p>
    </div>
    """, unsafe_allow_html=True)

    tab_names = list(CONTENT.keys())
    tabs = st.tabs(tab_names)
    for tab, name in zip(tabs, tab_names):
        section = CONTENT[name]
        with tab:
            cols = st.columns(2)
            for i, (term, defn) in enumerate(section["items"]):
                with cols[i % 2]:
                    glass_card(f"""
                    <div style="font-family:'Orbitron',sans-serif; font-size:1rem;
                                color:#00F5FF; margin-bottom:6px;">
                        {section['icon']} {term}
                    </div>
                    <div style="font-size:.86rem; color:#E6F1FF; line-height:1.6;">
                        {defn}
                    </div>
                    """)