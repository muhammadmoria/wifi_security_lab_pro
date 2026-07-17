import streamlit as st
from utils.theme import page_header, divider
from utils.components import glass_card, badge


ATTACKS = [
    {
        "name": "Evil Twin",
        "icon": "👿",
        "color": "#FF3B3B",
        "concept": "An attacker sets up a rogue AP with the same SSID as a legitimate network. Victims auto-associate to the stronger signal. The attacker becomes a transparent MITM.",
        "detection": [
            "Monitor for duplicate SSIDs with different BSSIDs.",
            "Use WIDS to flag BSSID/SSID mismatches.",
            "Clients should validate certificate (802.1X EAP-TLS).",
            "Compare signal strength against known-good baselines.",
        ],
        "defense": [
            "Deploy WPA3-Enterprise with certificate validation.",
            "Educate users to disable auto-connect for open networks.",
            "Use VPNs on untrusted networks.",
            "Implement 802.1X with mutual authentication.",
        ]
    },
    {
        "name": "Deauthentication",
        "icon": "🔌",
        "color": "#FFB000",
        "concept": "Spoofed management frames force clients off an AP. Used to capture handshakes (for offline analysis) or as a DoS. 802.11 management frames were historically unauthenticated.",
        "detection": [
            "WIDS alerts on bursts of deauth frames.",
            "Correlate deauths with new AP appearances (Evil Twin setup).",
            "Monitor for forged frames from non-associated sources.",
        ],
        "defense": [
            "Enable 802.11w (Protected Management Frames) — WPA3 mandates it.",
            "Upgrade clients and APs to WPA3.",
            "Segment critical infrastructure off WiFi entirely.",
        ]
    },
    {
        "name": "Rogue AP",
        "icon": "🕵️",
        "color": "#FF3B3B",
        "concept": "An unauthorized AP plugged into the internal network. Often by an employee (shadow IT) or attacker with physical access. Bypasses perimeter controls.",
        "detection": [
            "Continuous wireless scanning of the premises.",
            "Network port security (802.1X on switches).",
            "Compare wired MAC tables against authorized AP inventory.",
            "RF spectrum monitoring for unknown signals.",
        ],
        "defense": [
            "Strict 802.1X on all switch ports.",
            "Physical security for network closets.",
            "Wireless IPS to contain rogue APs.",
            "Clear bring-your-own-device policy.",
        ]
    },
    {
        "name": "Captive Portal Abuse",
        "icon": "🌐",
        "color": "#FFB000",
        "concept": "Fake captive portals harvest credentials by imitating legitimate login pages. Often deployed over open WiFi with DNS hijacking.",
        "detection": [
            "Validate HTTPS certificates on captive portals.",
            "Warn users on HTTP form submits.",
            "Browser-based captive portal detection compares known-good responses.",
        ],
        "defense": [
            "Never enter credentials on HTTP pages.",
            "Use HSTS-preloaded sites.",
            "Educate users on URL inspection.",
            "Prefer mobile hotspot over unknown open WiFi.",
        ]
    },
    {
        "name": "Handshake Capture",
        "icon": "🤝",
        "color": "#8A2EFF",
        "concept": "The 4-way WPA2 handshake can be passively captured when a client joins an AP. The hash can then be subjected to offline dictionary analysis. WPA3's SAE resists this.",
        "detection": [
            "WIDS alert on deauth-then-reassociate sequences.",
            "Monitor for prolonged monitor-mode interfaces nearby.",
        ],
        "defense": [
            "Migrate to WPA3-Personal (SAE).",
            "Use a 16+ character random passphrase.",
            "Disable PMKID on APs.",
            "Segment IoT devices that can't upgrade.",
        ]
    },
    {
        "name": "Packet Sniffing",
        "icon": "👃",
        "color": "#FFB000",
        "concept": "A wireless interface in monitor mode captures all frames in range. On open networks, all traffic is plaintext. On WPA2, only encrypted frames are seen (until handshake captured).",
        "detection": [
            "Wireless IPS detects monitor-mode adapters via RF fingerprinting.",
            "Physical security sweeps for unknown devices.",
        ],
        "defense": [
            "Always use HTTPS/TLS.",
            "Use WPA3 — encrypted even pre-handshake.",
            "VPN tunnel over untrusted WiFi.",
            "Disable auto-connect to open networks.",
        ]
    },
    {
        "name": "Social Engineering",
        "icon": "🎭",
        "color": "#FF3B3B",
        "concept": "Manipulating users into revealing credentials or connecting to malicious APs. 'Free_Airport_WiFi' is a classic evil-twin lure. Technical controls are ineffective — user behavior is the target.",
        "detection": [
            "User-reported suspicious networks.",
            "WIDS flagging SSIDs impersonating corporate names.",
        ],
        "defense": [
            "Security awareness training (phishing simulations).",
            "Clear policy on connecting to public WiFi.",
            "Mandatory VPN for remote workers.",
            "Phishing-resistant MFA everywhere.",
        ]
    },
    {
        "name": "Man-in-the-Middle (MITM)",
        "icon": "🧍‍♂️⚡🧍‍♂️",
        "color": "#FF3B3B",
        "concept": "Attacker transparently relays (and possibly alters) traffic between victim and destination. Achieved via ARP spoofing, evil twin, or DNS spoofing.",
        "detection": [
            "ARP table monitoring for duplicate MACs.",
            "DNS response anomaly detection.",
            "TLS certificate pinning alerts.",
        ],
        "defense": [
            "Enforce HTTPS with HSTS.",
            "Dynamic ARP inspection on switches.",
            "DNSSEC validation.",
            "VPN on untrusted networks.",
        ]
    },
    {
        "name": "ARP Spoofing",
        "icon": "🎯",
        "color": "#FFB000",
        "concept": "Attacker sends forged ARP replies associating their MAC with the gateway's IP. Traffic intended for the gateway is routed through the attacker.",
        "detection": [
            "Switch logs showing MAC flap on gateway port.",
            "IDS rules for gratuitous ARP floods.",
            "Endpoint ARP table monitoring.",
        ],
        "defense": [
            "Dynamic ARP Inspection (DAI) on managed switches.",
            "Static ARP entries for critical hosts.",
            "Network segmentation limits blast radius.",
        ]
    },
    {
        "name": "DNS Spoofing",
        "icon": "🧭",
        "color": "#FFB000",
        "concept": "Attacker injects forged DNS responses, redirecting victims to malicious sites. Achieved via MITM or compromise of an upstream resolver.",
        "detection": [
            "DNS response correlation against known-good resolvers.",
            "TLS certificate mismatch alerts.",
            "Anomalous TTL values in responses.",
        ],
        "defense": [
            "DNSSEC validation end-to-end.",
            "DoH/DoT to encrypt DNS queries.",
            "Pin trusted resolver IPs.",
            "HSTS preload for critical domains.",
        ]
    },
]


def main():
    page_header("Cyber Attack Education", "CONCEPTUAL THREAT MODELING · DETECTION · DEFENSE", "⚡")

    st.markdown("""
    <div class="glass-card content-z" style="margin-bottom:24px; border-color:rgba(255,59,59,0.3);">
        <div style="font-family:'Orbitron'; color:#FF3B3B; font-size:.85rem;
                    letter-spacing:1.5px; margin-bottom:8px;">⚠ IMPORTANT</div>
        <p style="font-size:.88rem; line-height:1.6;">
            This module explains attacks <b>conceptually only</b>. No exploit code,
            step-by-step instructions, or operational tooling is provided. The goal
            is defensive understanding — how attacks work, how to detect them, and
            how to defend against them.
        </p>
    </div>
    """, unsafe_allow_html=True)

    for atk in ATTACKS:
        with st.expander(f"{atk['icon']}  {atk['name']}", expanded=False):
            c1, c2, c3 = st.columns([1.4, 1, 1])
            with c1:
                glass_card(f"""
                <div style="font-family:'Orbitron'; color:{atk['color']};
                            font-size:.85rem; letter-spacing:1.5px; margin-bottom:8px;">
                    HOW IT WORKS (CONCEPTUAL)
                </div>
                <div style="font-size:.86rem; line-height:1.65; color:#E6F1FF;">
                    {atk['concept']}
                </div>
                """)
            with c2:
                glass_card(f"""
                <div style="font-family:'Orbitron'; color:#00F5FF;
                            font-size:.85rem; letter-spacing:1.5px; margin-bottom:8px;">
                    🔍 DETECTION
                </div>
                <ul style="font-size:.84rem; line-height:1.7; color:#E6F1FF; padding-left:18px;">
                    {''.join(f'<li>{d}</li>' for d in atk['detection'])}
                </ul>
                """)
            with c3:
                glass_card(f"""
                <div style="font-family:'Orbitron'; color:#00FF88;
                            font-size:.85rem; letter-spacing:1.5px; margin-bottom:8px;">
                    🛡 DEFENSE
                </div>
                <ul style="font-size:.84rem; line-height:1.7; color:#E6F1FF; padding-left:18px;">
                    {''.join(f'<li>{d}</li>' for d in atk['defense'])}
                </ul>
                """)