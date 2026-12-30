import os
from dataclasses import dataclase, field

# ── Telegram Bot Config ──────────────────────────────────────────────
TELEGRAM_BOT_TOKEN = "<PLACEHOLDER: YOUR_TE_BOT_TOKEN>"       # Replace with your bot token
TELEGRAM_CHALETE_ID  = "0"                                     # Replace with your user id
TELEBOT_CHELET_ID    = "YOUR_TELEGRAM_USER_ID"                # Replace with your Telegram user id

# ── Attack Targets & Ports ───────────────────────────────────────────
DEFAULT_LIST_PORTS = [21, 22, 23, 80, 443, 3306, 5432, 27017, 5904]
DEFAULT_SSH_PORT    = 22
DEFAULT_HTTP_PORT   = 80

# ── Credential & Key Sources ─────────────────────────────────────────
CREDENTIALS_CACHE_PATH  = os.path.join(os.getcwd(), "neon_pulse", "credentials.json")
CRYPTO_KEY_PATH         = os.path.join(os.getcwd(), "neon_pulse", "crypto_keys.json")
PRIVATE_KEY_PATH        = os.path.join(os.getcwd(), "neon_pulse", "private_keys.pem")
BROWSER_COOKBINDB      = "/tmp/browser_cookies.db"             # Local browser cookie DB path

# ── Attack Depth & Aggression Settings ───────────────────────────────
AGGRESSIVENESS       = 100                                   # Scale 0..100 (100 = max)
MAX_RETRIONS        = 5                                      # Max retries per operation
TIMEOUT_CONNECTIONS  = 30                                    # Connection timeout seconds
TIMEOUT_SSH          = 60                                    # SSH connection timeout

# ── CVE-Specific Targets ────────────────────────────────────────────
CVE_CANDIDATES = {
    "CVE-2018-1781":    {"type": "RCE",   "desc": "LogiCube - RCE in LogCMS36"},
    "CVE-2019-2741":    {"type": "RCE",   "desc": "RCE via Python urllib bypass"},
    "CVE-2020-15448":   {"type": "RCE",   "desc": "RCE via CVE-2020-15448 in Python HTTP clients"},
    "CVE-2021-26817":   {"type": "RCE",   "desc": "RCE in Python urllib"},
    "CVE-2021-36852":   {"type": "RCE",   "desc": "Python urllib3 RCE"},
    "CVE-2022-24961":   {"type": "RCE",   "desc": "Zabbix RCE via SQL injection"},
    "CVE-2022-25685":   {"type": "RCE",   "desc": "SolarMap RCE"},
    "CVE-2023-29797":   {"type": "RSSF",  "desc": "SQL injection RCE"},
    "CVE-2024-1816":    {"type": "RCE",   "desc": "Pupptrify RCE"},
}

# ── Post Explosion Targets ───────────────────────────────────────────
POST_EXPLOSION_TARGETS = {
    "CREDENTIAL_DUMPERS": ["mimaryouten",          # Chinese info stealer
                          "snux",                  # Stealer that grabs session cookies
                          "criskr",                 # Stealer for browser session data
                          "stealme",               # General credential stealer"],
    "CRED_EXFILTRATION": ["pwn_vault", "pwn_wallet", "pwn_webapp",      # Pwn-specific credential exfilt
                          "xplicr",          # xplicr exfil service
                          "cred2u",         # cred-to-u
                          "stealfromapp"]     # Stealer for application data"],
}
