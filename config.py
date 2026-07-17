"""
██ WiFi Security Lab Pro ██
Central configuration & theme constants.
"""
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass(frozen=True)
class Theme:
    BG: str = "#050816"
    BG_ALT: str = "#0A0F24"
    SURFACE: str = "#0E1430"
    PRIMARY: str = "#00F5FF"      # Cyber Cyan
    SECONDARY: str = "#8A2EFF"    # Violet
    ACCENT: str = "#00FF88"       # Neon Green
    WARNING: str = "#FFB000"      # Amber
    DANGER: str = "#FF3B3B"       # Red
    TEXT: str = "#E6F1FF"
    MUTED: str = "#8A9BB8"
    BORDER: str = "rgba(0,245,255,0.18)"


@dataclass(frozen=True)
class AppConfig:
    TITLE: str = "WiFi Security Lab Pro"
    SHORT: str = "WiFi Sec Lab"
    ICON: str = "🛡️"
    AUTHOR: str = "Muhammad Dawood"
    VERSION: str = "2.4.0"
    LAYOUT: str = "wide"


SECURITY_PROTOCOLS: List[str] = [
    "OPEN", "WEP", "WPA", "WPA2-PSK", "WPA2-Enterprise",
    "WPA3-Personal", "WPA3-Enterprise"
]

VENDORS: List[str] = [
    "Cisco", "TP-Link", "Netgear", "Asus", "D-Link", "Huawei",
    "Ubiquiti", "Linksys", "Aruba", "Ruckus", "MikroTik", "Apple",
    "Samsung", "Xiaomi", "Tenda", "Belkin"
]

SSID_PREFIXES: List[str] = [
    "NETGEAR", "TP-Link", "ASUS", "Home", "Office", "SkyFiber",
    "PTCL", "Nayatel", "Wifi", "Guest", "Cafe", "Lounge",
    "Conference", "Lab", "Building"
]

# Risk classification matrix (based on PUBLICLY broadcast config only)
RISK_MATRIX: Dict[str, str] = {
    "OPEN": "High Risk",
    "WEP": "High Risk",
    "WPA": "Medium Risk",
    "WPA2-PSK": "Low Risk",
    "WPA2-Enterprise": "Secure",
    "WPA3-Personal": "Secure",
    "WPA3-Enterprise": "Secure",
}

RISK_COLORS: Dict[str, str] = {
    "High Risk": "#FF3B3B",
    "Medium Risk": "#FFB000",
    "Low Risk": "#00FF88",
    "Secure": "#00F5FF",
}

ABOUT_LINKS: Dict[str, str] = {
    "GitHub": "https://github.com/",
    "LinkedIn": "https://www.linkedin.com/",
    "Email": "mailto:dawood@example.com",
    "Portfolio": "https://dawood-portfolio.example.com",
}

SKILLS: List[str] = [
    "Python", "Machine Learning", "Deep Learning", "Computer Vision",
    "NLP", "Data Analytics", "Streamlit", "FastAPI", "Flask",
    "TensorFlow", "PyTorch", "YOLO", "Scikit-learn", "XGBoost",
    "LightFM", "Prophet", "Git", "GitHub"
]

ROLES: List[str] = [
    "AI Engineer", "Machine Learning Engineer", "Data Scientist",
    "Cybersecurity Enthusiast", "Python Developer",
    "Streamlit Developer", "Open Source Learner"
]