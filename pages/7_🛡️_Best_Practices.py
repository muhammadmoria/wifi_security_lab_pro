import streamlit as st
from utils.theme import page_header, divider
from utils.components import glass_card, badge


PRACTICES = [
    {
        "title": "Use Strong, Unique Passphrases",
        "icon": "🔑",
        "color": "#00F5FF",
        "desc": "A WPA2-PSK is only as strong as the underlying passphrase. Use ≥16 chars with mixed case, digits, symbols. A passphrase like 'correct-horse-battery-staple-9' beats 'P@ssw0rd123' every time.",
        "checklist": [
            "≥16 characters",
            "Not in any breach dictionary",
            "Unique per network",
            "Stored in a password manager",
        ]
    },
    {
        "title": "Upgrade to WPA3",
        "icon": "🛡️",
        "color": "#00FF88",
        "desc": "WPA3 replaces PSK with SAE, providing forward secrecy and resistance to offline dictionary attacks. WPA3-Enterprise offers 192-bit cryptographic strength.",
        "checklist": [
            "AP supports WPA3",
            "All clients support WPA3",
            "Disable WPA2 transition mode if possible",
            "Use WPA3-Enterprise for org networks",
        ]
    },
    {
        "title": "Keep Firmware Updated",
        "icon": "🔄",
        "color": "#8A2EFF",
        "desc": "Router firmware patches critical CVEs (e.g., KRACK, FragAttacks, BlueBorne). Subscribe to vendor advisories and apply patches within 30 days.",
        "checklist": [
            "Auto-update enabled (if supported)",
            "Subscribe to vendor CVE feed",
            "Patch within 30 days of release",
            "Retire EOL hardware",
        ]
    },
    {
        "title": "Disable WPS",
        "icon": "🚫",
        "color": "#FF3B3B",
        "desc": "WPS PIN is vulnerable to brute-force (Pixie Dust, online PIN attacks). Disable it entirely — even on consumer routers labeled 'secure'.",
        "checklist": [
            "WPS PIN disabled",
            "WPS push-button disabled if not used",
            "Verify via re-scan after config change",
        ]
    },
    {
        "title": "Deploy Guest Networks",
        "icon": "🚪",
        "color": "#FFB000",
        "desc": "Isolate visitors and IoT devices onto a separate VLAN. Enable client isolation to prevent lateral movement. Guest should never reach internal subnets.",
        "checklist": [
            "Separate SSID for guests",
            "Client isolation enabled",
            "VLAN segmentation enforced",
            "Bandwidth limits for fairness",
        ]
    },
    {
        "title": "Network Segmentation",
        "icon": "🧩",
        "color": "#00F5FF",
        "desc": "Place IoT, guest, and trusted devices on isolated VLANs with firewall policies between them. Limit east-west traffic. Critical assets belong on wired networks.",
        "checklist": [
            "VLAN per trust zone",
            "Inter-VLAN firewall rules",
            "IoT on isolated VLAN",
            "Critical assets wired only",
        ]
    },
    {
        "title": "Use a VPN",
        "icon": "🔐",
        "color": "#00FF88",
        "desc": "On untrusted networks (cafes, airports, hotels), always tunnel through a trusted VPN. Protects against MITM, sniffing, and captive portal injection.",
        "checklist": [
            "VPN always-on for remote workers",
            "Split-tunnel configured correctly",
            "Kill switch enabled",
            "VPN provider audited",
        ]
    },
    {
        "title": "Continuous Monitoring",
        "icon": "📡",
        "color": "#8A2EFF",
        "desc": "Deploy WIDS/WIPS to detect rogue APs, evil twins, and deauth floods. Monitor switch MAC tables for unauthorized devices. Review logs weekly.",
        "checklist": [
            "WIDS deployed",
            "Switch port security (802.1X)",
            "Weekly log review",
            "Incident response runbook",
        ]
    },
]


def main():
    page_header("Best Practices Checklist", "ACTIONABLE HARDENING · DEFENSIVE POSTURE", "🛡️")

    st.markdown("""
    <div class="glass-card content-z" style="margin-bottom:24px;">
        <p style="font-size:.9rem; line-height:1.6;">
            A modern wireless security checklist. Tick off each item as you
            harden your environment. Items marked below persist for this session.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if "bp_state" not in st.session_state:
        st.session_state.bp_state = {}

    for p in PRACTICES:
        with st.expander(f"{p['icon']}  {p['title']}", expanded=False):
            c1, c2 = st.columns([1.4, 1])
            with c1:
                glass_card(f"""
                <div style="font-family:'Orbitron'; color:{p['color']};
                            font-size:.85rem; letter-spacing:1.5px; margin-bottom:8px;">
                    {p['title'].upper()}
                </div>
                <div style="font-size:.86rem; line-height:1.65; color:#E6F1FF;">
                    {p['desc']}
                </div>
                """)
            with c2:
                glass_card(f"""
                <div style="font-family:'Orbitron'; color:#00FF88;
                            font-size:.8rem; letter-spacing:1.5px; margin-bottom:8px;">
                    ✓ CHECKLIST
                </div>
                <div style="font-size:.84rem; line-height:1.9; color:#E6F1FF;">
                    {''.join(f'☐ {c}<br>' for c in p['checklist'])}
                </div>
                """)
                st.session_state.bp_state[p["title"]] = st.checkbox(
                    "Mark as implemented", key=f"chk_{p['title']}"
                )

    divider()

    implemented = sum(1 for v in st.session_state.bp_state.values() if v)
    total = len(PRACTICES)
    pct = int(implemented / total * 100) if total else 0
    st.markdown(f"""
    <div class="glass-card content-z" style="text-align:center;">
        <div style="font-family:'Orbitron'; font-size:2.2rem;
                    background:linear-gradient(135deg,#00F5FF,#00FF88);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
            {pct}% Hardened
        </div>
        <div style="color:#8A9BB8; font-size:.82rem; margin-top:4px;">
            {implemented}/{total} practices implemented this session
        </div>
        <div style="margin-top:14px; height:8px; background:rgba(0,245,255,0.1);
                    border-radius:999px; overflow:hidden;">
            <div style="width:{pct}%; height:100%;
                        background:linear-gradient(90deg,#00F5FF,#00FF88);
                        box-shadow:0 0 12px rgba(0,255,136,0.6);
                        transition:width .6s;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)