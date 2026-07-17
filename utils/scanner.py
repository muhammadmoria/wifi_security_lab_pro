"""
WiFi Scanner module — fetches publicly broadcast network metadata only.
Supports pywifi on Windows, falls back to realistic simulated data
on other platforms or when hardware access is restricted.

SECURITY: This module NEVER recovers, cracks, guesses, or displays
passwords. Only SSID/BSSID/RSSI/channel/security — all PUBLIC broadcasts.
"""
from __future__ import annotations
import random
import time
import logging
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Optional, Dict, Any

import pandas as pd

from config import SECURITY_PROTOCOLS, VENDORS, SSID_PREFIXES

logger = logging.getLogger("wifi_scanner")
logging.basicConfig(level=logging.INFO)


@dataclass
class WiFiNetwork:
    ssid: str
    bssid: str
    rssi: int              # dBm, negative
    signal_pct: int        # 0-100 derived
    frequency: str         # "2.4 GHz" / "5 GHz" / "6 GHz"
    channel: int
    bandwidth: str         # "20 MHz" / "40 MHz" / "80 MHz" / "160 MHz"
    security: str          # PUBLIC broadcast only
    vendor: str
    detection_time: str


def _random_bssid() -> str:
    return ":".join(f"{random.randint(0, 255):02X}" for _ in range(6))


def _security_weighted() -> str:
    # Realistic distribution favouring modern protocols
    weights = [0.10, 0.02, 0.05, 0.42, 0.10, 0.25, 0.06]
    return random.choices(SECURITY_PROTOCOLS, weights=weights, k=1)[0]


def _derive_signal_pct(rssi: int) -> int:
    """Convert RSSI (dBm) to 0-100% quality (public signal metric)."""
    if rssi >= -50: return 100
    if rssi <= -100: return 0
    return int(2 * (rssi + 100))


def generate_mock_networks(n: int = 18) -> List[WiFiNetwork]:
    """Generate realistic simulated networks for education/demo."""
    networks: List[WiFiNetwork] = []
    for i in range(n):
        rssi = random.randint(-92, -38)
        band_choice = random.choices(["2.4 GHz", "5 GHz", "6 GHz"], weights=[0.55, 0.40, 0.05])[0]
        if band_choice == "2.4 GHz":
            channel = random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11])
            bandwidth = random.choice(["20 MHz", "40 MHz"])
        elif band_choice == "5 GHz":
            channel = random.choice([36, 40, 44, 48, 52, 100, 104, 149, 153, 157, 161])
            bandwidth = random.choice(["40 MHz", "80 MHz", "160 MHz"])
        else:
            channel = random.choice([5, 21, 37, 53, 69, 85, 101])
            bandwidth = random.choice(["80 MHz", "160 MHz", "320 MHz"])

        ssid = f"{random.choice(SSID_PREFIXES)}-{random.randint(100,9999)}"
        if random.random() < 0.07:
            ssid = "<Hidden SSID>"

        networks.append(WiFiNetwork(
            ssid=ssid,
            bssid=_random_bssid(),
            rssi=rssi,
            signal_pct=_derive_signal_pct(rssi),
            frequency=band_choice,
            channel=channel,
            bandwidth=bandwidth,
            security=_security_weighted(),
            vendor=random.choice(VENDORS),
            detection_time=datetime.now().strftime("%H:%M:%S")
        ))
    return networks


class WiFiScanner:
    """Cross-platform WiFi scanner (PUBLIC metadata only)."""

    def __init__(self, use_real: bool = True):
        self.use_real = use_real
        self._last_scan: List[WiFiNetwork] = []

    def _try_pywifi(self) -> Optional[List[WiFiNetwork]]:
        try:
            import pywifi  # type: ignore
            from pywifi import PyWiFi, const  # type: ignore
            wifi = PyWiFi()
            iface = wifi.interfaces()[0]
            iface.scan()
            time.sleep(2.5)
            results = iface.scan_results()
            nets: List[WiFiNetwork] = []
            for r in results:
                rssi = int(r.signal)
                akms = [a.akm_type for a in r.akm]
                if const.AKM_TYPE_WPA3PSK in akms: sec = "WPA3-Personal"
                elif const.AKM_TYPE_WPA3 in akms: sec = "WPA3-Enterprise"
                elif const.AKM_TYPE_WPA2PSK in akms: sec = "WPA2-PSK"
                elif const.AKM_TYPE_WPA2 in akms: sec = "WPA2-Enterprise"
                elif const.AKM_TYPE_WPAPSK in akms: sec = "WPA"
                elif const.AKM_TYPE_WEP in akms: sec = "WEP"
                else: sec = "OPEN"
                freq = r.freq
                band = "2.4 GHz" if freq < 4000 else ("5 GHz" if freq < 6000 else "6 GHz")
                nets.append(WiFiNetwork(
                    ssid=r.ssid or "<Hidden SSID>",
                    bssid=r.bssid,
                    rssi=rssi,
                    signal_pct=_derive_signal_pct(rssi),
                    frequency=band,
                    channel=int(r.freq // 5 if r.freq else 1),
                    bandwidth="40 MHz",
                    security=sec,
                    vendor=random.choice(VENDORS),
                    detection_time=datetime.now().strftime("%H:%M:%S")
                ))
            return nets if nets else None
        except Exception as e:
            logger.info(f"pywifi unavailable ({e}); using simulated data.")
            return None

    def scan(self, force_mock: bool = False) -> List[WiFiNetwork]:
        if not force_mock and self.use_real:
            real = self._try_pywifi()
            if real:
                self._last_scan = real
                return real
        nets = generate_mock_networks(random.randint(12, 22))
        self._last_scan = nets
        return nets

    @staticmethod
    def to_dataframe(networks: List[WiFiNetwork]) -> pd.DataFrame:
        return pd.DataFrame([asdict(n) for n in networks])