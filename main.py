#!/usr/bin/env python3
# ================================================================
#   CYBER-GUARD-FXA-999
#   Advanced OSINT & Intelligence Gathering Tool
#   GitHub  : github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999
#   Author  : AshikurFXA
#   Version : 1.0
#   Only for Educational Purpose
# ================================================================

import os
import sys
import time
import socket
import requests
import subprocess
import concurrent.futures
from datetime import datetime
from colorama import init, Fore, Style

init(autoreset=True)

# ─── COLORS ─────────────────────────────────────────────────────
G  = Fore.GREEN
DG = Fore.LIGHTGREEN_EX
R  = Fore.RED
C  = Fore.CYAN
Y  = Fore.YELLOW
W  = Fore.WHITE
M  = Fore.MAGENTA
RS = Style.RESET_ALL
BD = Style.BRIGHT

# ─── BANNER ─────────────────────────────────────────────────────
BANNER = f"""
{G}{BD}
  ██████╗██╗   ██╗██████╗ ███████╗██████╗      ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗
 ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗    ██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗
 ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝    ██║  ███╗██║   ██║███████║██████╔╝██║  ██║
 ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗    ██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║
 ╚██████╗   ██║   ██████╔╝███████╗██║  ██║    ╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝
  ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝     ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝
{RS}
  {C}{'━' * 72}{RS}
  {Y}{BD}  ⚡  FXA-999  |  OSINT Intelligence Suite  |  v1.0  |  By AshikurFXA  ⚡{RS}
  {C}{'━' * 72}{RS}
"""

DISCLAIMER = f"""
{R}{BD}
  ╔══════════════════════════════════════════════════════════════════╗
  ║   ⚠  LEGAL DISCLAIMER  ⚠                                        ║
  ║                                                                  ║
  ║   This tool is created ONLY for Educational Purpose.             ║
  ║   Unauthorized use against any target is ILLEGAL.                ║
  ║   The developer holds NO responsibility for misuse.              ║
  ║   Use ONLY on systems you own or have written permission for.     ║
  ║   GitHub : ashikurfxa-tech/CYBER-GUARD-FXA-999                  ║
  ╚══════════════════════════════════════════════════════════════════╝
{RS}"""

MENU = f"""
  {DG}╔══════════════════════════════════════════════════════════════════╗{RS}
  {DG}║{RS}   {Y}{BD}CYBER-GUARD-FXA-999  —  OSINT Intelligence Suite{RS}
  {DG}╠══════════════════════════════════════════════════════════════════╣{RS}
  {DG}║{RS}
  {DG}║{RS}   {G}[ 01 ]{RS}  {C}📱  Phone OSINT         {RS}→  Location & carrier info by number
  {DG}║{RS}   {G}[ 02 ]{RS}  {C}📧  Gmail OSINT         {RS}→  Full info lookup by Gmail ID
  {DG}║{RS}   {G}[ 03 ]{RS}  {C}🌐  Platform Checker    {RS}→  Find platforms linked to Gmail
  {DG}║{RS}   {G}[ 04 ]{RS}  {C}👤  Username Search     {RS}→  Hunt profiles by username
  {DG}║{RS}   {G}[ 05 ]{RS}  {C}🔎  IP Tracker          {RS}→  Geolocation & ISP by IP
  {DG}║{RS}   {G}[ 06 ]{RS}  {C}🌍  Domain OSINT        {RS}→  DNS, WHOIS, headers, subdomains
  {DG}║{RS}   {G}[ 07 ]{RS}  {C}📲  Social Profile Hunt {RS}→  Find profiles by real name
  {DG}║{RS}   {G}[ 08 ]{RS}  {C}🛡   Full Profile Build  {RS}→  Combine all into one report
  {DG}║{RS}   {G}[ 09 ]{RS}  {C}ℹ   About FXA-999       {RS}→  Tool information
  {DG}║{RS}   {G}[ 00 ]{RS}  {R}❌  Exit               {RS}→  Quit
  {DG}║{RS}
  {DG}╚══════════════════════════════════════════════════════════════════╝{RS}
"""

# ─── HELPERS ────────────────────────────────────────────────────

def clear():
    os.system("clear" if os.name != "nt" else "cls")

def div():
    print(f"  {C}{'━' * 66}{RS}")

def pline(label: str, value: str, color=W):
    print(f"  {G}[+]{RS}  {C}{label:<24}{RS}: {color}{BD}{value}{RS}")

def good(m): print(f"  {G}[✓]{RS} {m}")
def bad(m):  print(f"  {R}[✗]{RS} {m}")
def info(m): print(f"  {C}[*]{RS} {m}")
def warn(m): print(f"  {Y}[!]{RS} {m}")

def ask(msg: str) -> str:
    return input(f"\n  {G}[FXA-999]{RS} {Y}{msg}{RS}: ").strip()

def pause():
    input(f"\n  {Y}[ Press Enter → Main Menu ]{RS}")

def loading(msg: str):
    print(f"\n  {C}[*]{RS} {msg}", end="", flush=True)
    for _ in range(5):
        time.sleep(0.25)
        print(f"{G}.{RS}", end="", flush=True)
    print(f" {G}{BD}Done{RS}\n")

def header(title: str):
    clear()
    print(BANNER)
    div()
    print(f"  {Y}{BD}  ⚡  {title}{RS}")
    div()
    print()

def save_result(filename: str, content: str):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    good(f"Saved → {W}{filename}{RS}")

def resolve_host(host: str) -> str:
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        return ""

# ─── [01] PHONE OSINT ───────────────────────────────────────────

COUNTRY_CODES = {
    "+880": "Bangladesh", "+91": "India", "+1": "USA / Canada",
    "+44": "United Kingdom", "+86": "China", "+81": "Japan",
    "+49": "Germany", "+33": "France", "+7": "Russia",
    "+55": "Brazil", "+61": "Australia", "+82": "South Korea",
    "+971": "UAE", "+966": "Saudi Arabia", "+92": "Pakistan",
    "+20": "Egypt", "+234": "Nigeria", "+27": "South Africa",
    "+62": "Indonesia", "+60": "Malaysia", "+65": "Singapore",
    "+66": "Thailand", "+90": "Turkey", "+98": "Iran",
    "+974": "Qatar", "+965": "Kuwait", "+973": "Bahrain",
    "+968": "Oman", "+351": "Portugal", "+34": "Spain",
    "+39": "Italy", "+31": "Netherlands", "+46": "Sweden",
    "+47": "Norway", "+45": "Denmark", "+358": "Finland",
    "+48": "Poland", "+380": "Ukraine", "+30": "Greece",
    "+420": "Czech Republic", "+36": "Hungary", "+40": "Romania",
}

def detect_country(number: str) -> str:
    for code in sorted(COUNTRY_CODES.keys(), key=lambda x: -len(x)):
        if number.startswith(code):
            return COUNTRY_CODES[code]
    return "Unknown"

def phone_osint():
    header("PHONE OSINT — Location & Info by Number")

    number = ask("Enter phone number with country code  (e.g. +8801XXXXXXXXX)")
    if not number or len(number) < 7:
        bad("Invalid number."); pause(); return

    loading("Analyzing phone number")

    result = {}

    # --- API attempt via ipapi / abstract equivalent
    try:
        r = requests.get(
            f"https://phonevalidation.abstractapi.com/v1/?api_key=free&phone={number}",
            timeout=8
        )
        data = r.json()
        if data.get("valid"):
            result = {
                "Number":          data.get("phone", number),
                "Country":         data.get("country", {}).get("name", "N/A"),
                "Country Code":    data.get("country", {}).get("code", "N/A"),
                "Location":        data.get("location", "N/A"),
                "Carrier":         data.get("carrier", "N/A"),
                "Line Type":       data.get("type", "N/A"),
                "Valid":           "Yes",
            }
    except Exception:
        pass

    # --- NumVerify fallback
    if not result:
        try:
            r2 = requests.get(
                f"http://apilayer.net/api/validate?access_key=free&number={number}",
                timeout=8
            )
            data2 = r2.json()
            if data2.get("valid"):
                result = {
                    "Number":         data2.get("number", number),
                    "Local Format":   data2.get("local_format", "N/A"),
                    "International":  data2.get("international_format", "N/A"),
                    "Country":        data2.get("country_name", "N/A"),
                    "Country Code":   data2.get("country_code", "N/A"),
                    "Location":       data2.get("location", "N/A"),
                    "Carrier":        data2.get("carrier", "N/A"),
                    "Line Type":      data2.get("line_type", "N/A"),
                    "Valid":          "Yes",
                }
        except Exception:
            pass

    # --- Local offline analysis (always runs)
    digits = "".join(filter(str.isdigit, number))
    local = {
        "Number (Input)":   number,
        "Detected Country": detect_country(number),
        "Total Digits":     str(len(digits)),
        "Format":           "E.164 (International)" if number.startswith("+") else "Local",
        "Analyzed At":      datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Tool":             "CYBER-GUARD-FXA-999",
    }
    local.update(result)
    result = local

    div()
    for label, val in result.items():
        col = G if val not in ("N/A", "Unknown", "") else Y
        pline(label, val, col)
    div()

    out = f"CYBER-GUARD-FXA-999 — Phone OSINT Report\n{'=' * 50}\n"
    out += f"Generated : {datetime.now()}\n\n"
    for k, v in result.items():
        out += f"{k:<24}: {v}\n"

    if ask("Save result? (y/n)").lower() == "y":
        save_result(f"phone_{digits}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt", out)
    pause()

# ─── [02] GMAIL OSINT ───────────────────────────────────────────

def gmail_osint():
    header("GMAIL OSINT — Full Info by Gmail ID")

    email = ask("Enter Gmail address  (e.g. target@gmail.com)")
    if "@" not in email:
        bad("Invalid email."); pause(); return

    loading("Gathering Gmail intelligence")

    username    = email.split("@")[0]
    domain      = email.split("@")[1]
    profile_url = f"https://profiles.google.com/{username}"

    result = {
        "Gmail Address":   email,
        "Username":        username,
        "Domain":          domain,
        "Profile URL":     profile_url,
        "Google Photos":   f"https://get.google.com/albumarchive/{username}",
        "Google Maps":     f"https://www.google.com/maps/contrib/{username}",
        "YouTube":         f"https://www.youtube.com/@{username}",
        "Google Plus":     f"https://plus.google.com/{username}",
        "Blogger":         f"https://{username}.blogspot.com",
        "Gravatar":        f"https://en.gravatar.com/{username}",
    }

    # MX record check to validate domain
    try:
        r = requests.get(
            f"https://dns.google/resolve?name={domain}&type=MX",
            timeout=6
        )
        data = r.json()
        mx = [a.get("data", "") for a in data.get("Answer", [])]
        result["MX Records"] = ", ".join(mx[:2]) if mx else "Not found"
    except Exception:
        result["MX Records"] = "Could not fetch"

    # Check if email exists via public haveibeenpwned (no key needed)
    try:
        hibp = requests.get(
            f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}",
            headers={"hibp-api-key": "free", "User-Agent": "CYBER-GUARD-FXA-999"},
            timeout=8
        )
        if hibp.status_code == 200:
            breaches = hibp.json()
            result["Data Breaches"] = str(len(breaches)) + " breach(es) found"
        elif hibp.status_code == 404:
            result["Data Breaches"] = "No breaches found"
        else:
            result["Data Breaches"] = "Could not check (API key needed)"
    except Exception:
        result["Data Breaches"] = "Could not check"

    result["Analyzed At"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    result["Tool"]        = "CYBER-GUARD-FXA-999"

    div()
    for label, val in result.items():
        col = G if "N/A" not in val and val else Y
        pline(label, val, col)
    div()

    out = f"CYBER-GUARD-FXA-999 — Gmail OSINT Report\n{'=' * 50}\n"
    out += f"Generated : {datetime.now()}\n\n"
    for k, v in result.items():
        out += f"{k:<24}: {v}\n"

    if ask("Save result? (y/n)").lower() == "y":
        fname = f"gmail_{username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_result(fname, out)
    pause()

# ─── [03] PLATFORM CHECKER ──────────────────────────────────────

PLATFORMS_EMAIL = [
    ("Google Account",   "https://accounts.google.com/signin/v2/identifier?Email={}"),
    ("GitHub",           "https://github.com/{}"),
    ("Gravatar",         "https://en.gravatar.com/{}"),
    ("Patreon",          "https://www.patreon.com/{}"),
    ("Disqus",           "https://disqus.com/by/{}/"),
    ("WordPress",        "https://{}.wordpress.com"),
    ("Blogger",          "https://{}.blogspot.com"),
    ("Medium",           "https://medium.com/@{}"),
    ("Adobe",            "https://account.adobe.com/"),
    ("Spotify",          "https://open.spotify.com/user/{}"),
    ("Pinterest",        "https://www.pinterest.com/{}"),
    ("Tumblr",           "https://{}.tumblr.com"),
    ("Flickr",           "https://www.flickr.com/people/{}"),
    ("Duolingo",         "https://www.duolingo.com/profile/{}"),
    ("Quora",            "https://www.quora.com/profile/{}"),
    ("Reddit",           "https://www.reddit.com/user/{}"),
    ("Steam",            "https://steamcommunity.com/id/{}"),
    ("Twitch",           "https://www.twitch.tv/{}"),
    ("Last.fm",          "https://www.last.fm/user/{}"),
    ("Keybase",          "https://keybase.io/{}"),
]

def check_platform(session, platform: str, url: str) -> tuple:
    try:
        r = session.get(url, timeout=6, allow_redirects=True)
        return (platform, url, r.status_code == 200)
    except Exception:
        return (platform, url, False)

def platform_checker():
    header("PLATFORM CHECKER — Find Platforms Linked to Gmail")

    email = ask("Enter Gmail address  (e.g. target@gmail.com)")
    if "@" not in email:
        bad("Invalid email."); pause(); return

    username = email.split("@")[0]
    info(f"Checking {len(PLATFORMS_EMAIL)} platforms for  '{W}{username}{RS}'...")
    div()

    found  = []
    missed = []

    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0"})

    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        futures = {
            executor.submit(
                check_platform,
                session,
                plat,
                url.format(username)
            ): plat
            for plat, url in PLATFORMS_EMAIL
        }
        for future in concurrent.futures.as_completed(futures):
            plat, url, exists = future.result()
            if exists:
                print(f"  {G}[FOUND]{RS}  {C}{plat:<20}{RS}  {W}{url}{RS}")
                found.append((plat, url))
            else:
                print(f"  {R}[  --  ]{RS}  {Y}{plat}{RS}")
                missed.append(plat)

    div()
    good(f"{G}{len(found)}{RS} platform(s) found  |  {R}{len(missed)}{RS} not found")

    out = f"CYBER-GUARD-FXA-999 — Platform Checker Report\n{'=' * 50}\n"
    out += f"Email     : {email}\nUsername  : {username}\nDate      : {datetime.now()}\n\n"
    out += "[FOUND]\n"
    for p, u in found:
        out += f"  {p:<20}: {u}\n"
    out += "\n[NOT FOUND]\n"
    for p in missed:
        out += f"  {p}\n"

    if ask("Save result? (y/n)").lower() == "y":
        fname = f"platforms_{username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_result(fname, out)
    pause()

# ─── [04] USERNAME SEARCH ───────────────────────────────────────

PLATFORMS_USER = [
    ("GitHub",      "https://github.com/{}"),
    ("Twitter/X",   "https://twitter.com/{}"),
    ("Instagram",   "https://www.instagram.com/{}"),
    ("Reddit",      "https://www.reddit.com/user/{}"),
    ("TikTok",      "https://www.tiktok.com/@{}"),
    ("Pinterest",   "https://www.pinterest.com/{}"),
    ("Tumblr",      "https://{}.tumblr.com"),
    ("Twitch",      "https://www.twitch.tv/{}"),
    ("YouTube",     "https://www.youtube.com/@{}"),
    ("Medium",      "https://medium.com/@{}"),
    ("Dev.to",      "https://dev.to/{}"),
    ("GitLab",      "https://gitlab.com/{}"),
    ("Keybase",     "https://keybase.io/{}"),
    ("Replit",      "https://replit.com/@{}"),
    ("Pastebin",    "https://pastebin.com/u/{}"),
    ("Steam",       "https://steamcommunity.com/id/{}"),
    ("Spotify",     "https://open.spotify.com/user/{}"),
    ("Last.fm",     "https://www.last.fm/user/{}"),
    ("Duolingo",    "https://www.duolingo.com/profile/{}"),
    ("Flickr",      "https://www.flickr.com/people/{}"),
    ("Quora",       "https://www.quora.com/profile/{}"),
    ("HackerNews",  "https://news.ycombinator.com/user?id={}"),
    ("Gravatar",    "https://en.gravatar.com/{}"),
    ("Disqus",      "https://disqus.com/by/{}/"),
]

def username_search():
    header("USERNAME SEARCH — Hunt Profiles Across Platforms")

    username = ask("Enter username to search")
    if not username:
        bad("No username entered."); pause(); return

    info(f"Scanning {len(PLATFORMS_USER)} platforms for '{W}{username}{RS}'...")
    div()

    found = []
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0"})

    with concurrent.futures.ThreadPoolExecutor(max_workers=30) as executor:
        futures = {
            executor.submit(
                check_platform,
                session,
                plat,
                url.format(username)
            ): plat
            for plat, url in PLATFORMS_USER
        }
        for future in concurrent.futures.as_completed(futures):
            plat, url, exists = future.result()
            if exists:
                print(f"  {G}[FOUND]{RS}  {C}{plat:<16}{RS}  {W}{url}{RS}")
                found.append((plat, url))
            else:
                print(f"  {R}[  --  ]{RS}  {Y}{plat}{RS}")

    div()
    good(f"{G}{len(found)}{RS} profile(s) found out of {len(PLATFORMS_USER)} platforms")

    if found and ask("Save result? (y/n)").lower() == "y":
        out = f"CYBER-GUARD-FXA-999 — Username Search\n{'=' * 50}\n"
        out += f"Username : {username}\nDate     : {datetime.now()}\n\n"
        for p, u in found:
            out += f"{p:<18}: {u}\n"
        fname = f"username_{username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_result(fname, out)
    pause()

# ─── [05] IP TRACKER ────────────────────────────────────────────

def ip_tracker():
    header("IP TRACKER — Geolocation & ISP by IP")

    ip_input = ask("Enter IP address  (or press Enter for your own IP)")

    if not ip_input:
        try:
            ip_input = requests.get("https://api.ipify.org", timeout=5).text.strip()
            info(f"Your public IP: {W}{ip_input}{RS}")
        except Exception:
            bad("Could not fetch public IP."); pause(); return

    loading(f"Tracking {ip_input}")

    try:
        r = requests.get(f"https://ipapi.co/{ip_input}/json/", timeout=8)
        data = r.json()

        if "error" in data:
            bad(f"API error: {data.get('reason','unknown')}"); pause(); return

        result = {
            "IP Address":       data.get("ip",           "N/A"),
            "Hostname":         data.get("hostname",      "N/A"),
            "City":             data.get("city",          "N/A"),
            "Region":           data.get("region",        "N/A"),
            "Country":          data.get("country_name",  "N/A"),
            "Country Code":     data.get("country_code",  "N/A"),
            "Continent":        data.get("continent_code","N/A"),
            "Postal Code":      data.get("postal",        "N/A"),
            "Latitude":         str(data.get("latitude",  "N/A")),
            "Longitude":        str(data.get("longitude", "N/A")),
            "Timezone":         data.get("timezone",      "N/A"),
            "UTC Offset":       data.get("utc_offset",    "N/A"),
            "ISP / Org":        data.get("org",           "N/A"),
            "ASN":              str(data.get("asn",       "N/A")),
            "Currency":         data.get("currency_name", "N/A"),
            "Calling Code":     data.get("country_calling_code", "N/A"),
            "Languages":        data.get("languages",     "N/A"),
            "Google Maps":      f"https://maps.google.com/?q={data.get('latitude')},{data.get('longitude')}",
            "Analyzed At":      datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        div()
        for label, val in result.items():
            col = G if val not in ("N/A", "") else Y
            pline(label, val, col)
        div()

        out = f"CYBER-GUARD-FXA-999 — IP Tracker Report\n{'=' * 50}\n"
        out += f"Generated : {datetime.now()}\n\n"
        for k, v in result.items():
            out += f"{k:<24}: {v}\n"

        if ask("Save result? (y/n)").lower() == "y":
            fname = f"ip_{ip_input.replace('.','_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            save_result(fname, out)

    except requests.exceptions.ConnectionError:
        bad("No internet connection.")
    except Exception as ex:
        bad(f"Error: {ex}")

    pause()

# ─── [06] DOMAIN OSINT ──────────────────────────────────────────

SUBDOMAINS = [
    "www","mail","ftp","admin","api","app","blog","cdn","chat","cpanel",
    "dashboard","dev","docs","email","forum","git","help","imap","login",
    "m","mobile","mx","ns1","ns2","old","pop","portal","remote","secure",
    "shop","smtp","ssh","staging","static","support","test","upload","vpn",
    "web","webmail","wiki","beta","alpha","demo","cloud","db","files",
    "images","img","media","store","search","status","assets","backup",
    "config","data","internal","labs","legacy","sandbox","server","services",
]

def check_sub(sub: str, domain: str) -> tuple:
    full = f"{sub}.{domain}"
    ip   = resolve_host(full)
    return (full, ip)

def domain_osint():
    header("DOMAIN OSINT — DNS, Headers & Subdomain Scan")

    domain = ask("Enter domain  (e.g. example.com)")
    domain = domain.replace("http://","").replace("https://","").strip("/")
    if not domain or "." not in domain:
        bad("Invalid domain."); pause(); return

    ip = resolve_host(domain)
    out = f"CYBER-GUARD-FXA-999 — Domain OSINT\n{'=' * 50}\nDomain: {domain}\nDate  : {datetime.now()}\n\n"

    # Basic IP
    div()
    pline("Domain",   domain, W)
    pline("IP",       ip if ip else "Could not resolve", G if ip else R)

    # HTTP Headers
    info("Fetching HTTP headers...")
    try:
        r = requests.get(f"https://{domain}", timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        important = ["Server","X-Powered-By","Content-Type","X-Frame-Options",
                     "Strict-Transport-Security","X-Content-Type-Options","CF-Ray"]
        for h in important:
            val = r.headers.get(h, "Not present")
            pline(f"Header: {h}", val, C if val != "Not present" else Y)
            out += f"Header {h:<28}: {val}\n"
    except Exception as ex:
        warn(f"Header fetch failed: {ex}")

    # DNS Records
    div()
    info("Fetching DNS records...")
    for rtype in ["A","AAAA","MX","NS","TXT","CNAME"]:
        try:
            r = requests.get(
                f"https://dns.google/resolve?name={domain}&type={rtype}", timeout=5
            )
            answers = r.json().get("Answer", [])
            if answers:
                for a in answers[:2]:
                    val = a.get("data","")
                    pline(f"DNS {rtype}", val, DG)
                    out += f"DNS {rtype:<26}: {val}\n"
        except Exception:
            pass

    # Subdomain scan
    div()
    info(f"Scanning {len(SUBDOMAINS)} subdomains...")
    found_subs = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        futures = [executor.submit(check_sub, s, domain) for s in SUBDOMAINS]
        for f in concurrent.futures.as_completed(futures):
            full, fip = f.result()
            if fip:
                print(f"  {G}[SUB]{RS}  {C}{full:<40}{RS}  {W}{fip}{RS}")
                found_subs.append((full, fip))
                out += f"Subdomain: {full:<36} -> {fip}\n"

    div()
    good(f"{len(found_subs)} subdomain(s) found")

    if ask("Save result? (y/n)").lower() == "y":
        fname = f"domain_{domain.replace('.','_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_result(fname, out)
    pause()

# ─── [07] SOCIAL PROFILE HUNT BY NAME ──────────────────────────

def social_profile_hunt():
    header("SOCIAL PROFILE HUNT — Find Profiles by Real Name")

    name = ask("Enter full name  (e.g. John Doe)")
    if not name:
        bad("No name entered."); pause(); return

    encoded = name.replace(" ", "+")
    encoded_dash = name.replace(" ", "-")
    encoded_dot  = name.replace(" ", ".")
    encoded_none = name.replace(" ", "")

    profiles = [
        ("Facebook Search",    f"https://www.facebook.com/search/people/?q={encoded}"),
        ("LinkedIn Search",    f"https://www.linkedin.com/search/results/people/?keywords={encoded}"),
        ("Twitter/X Search",   f"https://twitter.com/search?q={encoded}&f=user"),
        ("Instagram Search",   f"https://www.instagram.com/{encoded_none}/"),
        ("Google People",      f"https://www.google.com/search?q={encoded}+site:linkedin.com+OR+site:twitter.com"),
        ("GitHub",             f"https://github.com/{encoded_none}"),
        ("Reddit",             f"https://www.reddit.com/search/?q={encoded}&type=user"),
        ("YouTube",            f"https://www.youtube.com/@{encoded_none}"),
        ("TikTok",             f"https://www.tiktok.com/@{encoded_none}"),
        ("Pinterest",          f"https://www.pinterest.com/{encoded_none}/"),
        ("Quora",              f"https://www.quora.com/profile/{encoded_dash}"),
        ("Medium",             f"https://medium.com/@{encoded_none}"),
        ("Tumblr",             f"https://{encoded_none}.tumblr.com"),
        ("WordPress",          f"https://{encoded_none}.wordpress.com"),
    ]

    div()
    info(f"Search links generated for  '{W}{name}{RS}'")
    div()

    out = f"CYBER-GUARD-FXA-999 — Social Profile Hunt\n{'=' * 50}\nName : {name}\nDate : {datetime.now()}\n\n"
    for plat, url in profiles:
        print(f"  {G}[LINK]{RS}  {C}{plat:<22}{RS}  {W}{url}{RS}")
        out += f"{plat:<24}: {url}\n"

    div()
    warn("Open these links manually to verify — no auto-login needed.")

    if ask("Save links? (y/n)").lower() == "y":
        fname = f"social_{encoded_none}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        save_result(fname, out)
    pause()

# ─── [08] FULL PROFILE BUILD ────────────────────────────────────

def full_profile_build():
    header("FULL PROFILE BUILD — Combine All Into One Report")

    warn("This module collects all available info into one profile file.")
    name    = ask("Full name  (optional, press Enter to skip)")
    email   = ask("Gmail / Email  (optional, press Enter to skip)")
    phone   = ask("Phone number  (optional, press Enter to skip)")
    username= ask("Username  (optional, press Enter to skip)")
    ip_addr = ask("IP address  (optional, press Enter to skip)")

    out  = f"CYBER-GUARD-FXA-999 — FULL PROFILE REPORT\n{'=' * 60}\n"
    out += f"Generated  : {datetime.now()}\n\n"
    out += f"{'─' * 40}\nINPUT SUMMARY\n{'─' * 40}\n"
    out += f"Name     : {name     or 'Not provided'}\n"
    out += f"Email    : {email    or 'Not provided'}\n"
    out += f"Phone    : {phone    or 'Not provided'}\n"
    out += f"Username : {username or 'Not provided'}\n"
    out += f"IP       : {ip_addr  or 'Not provided'}\n\n"

    loading("Building profile")

    # Phone section
    if phone:
        out += f"\n{'─' * 40}\nPHONE ANALYSIS\n{'─' * 40}\n"
        local = analyze_phone_local(phone)
        for k, v in local.items():
            out += f"{k:<24}: {v}\n"

    # Gmail section
    if email and "@" in email:
        out += f"\n{'─' * 40}\nGMAIL OSINT\n{'─' * 40}\n"
        uname = email.split("@")[0]
        out += f"Username        : {uname}\n"
        out += f"Profile URL     : https://profiles.google.com/{uname}\n"
        out += f"YouTube         : https://www.youtube.com/@{uname}\n"
        out += f"Blogger         : https://{uname}.blogspot.com\n"
        out += f"Gravatar        : https://en.gravatar.com/{uname}\n"

    # IP section
    if ip_addr:
        out += f"\n{'─' * 40}\nIP GEOLOCATION\n{'─' * 40}\n"
        try:
            r = requests.get(f"https://ipapi.co/{ip_addr}/json/", timeout=8)
            data = r.json()
            for field in ["ip","city","region","country_name","org","timezone"]:
                out += f"{field:<24}: {data.get(field,'N/A')}\n"
        except Exception:
            out += "Could not fetch IP data.\n"

    # Username section
    if username:
        out += f"\n{'─' * 40}\nUSERNAME PLATFORM LINKS\n{'─' * 40}\n"
        for plat, url_tmpl in PLATFORMS_USER[:10]:
            out += f"{plat:<18}: {url_tmpl.format(username)}\n"

    # Name search links
    if name:
        out += f"\n{'─' * 40}\nSOCIAL SEARCH LINKS\n{'─' * 40}\n"
        enc = name.replace(" ", "+")
        encn = name.replace(" ", "")
        out += f"LinkedIn : https://www.linkedin.com/search/results/people/?keywords={enc}\n"
        out += f"Facebook : https://www.facebook.com/search/people/?q={enc}\n"
        out += f"Twitter  : https://twitter.com/search?q={enc}&f=user\n"
        out += f"GitHub   : https://github.com/{encn}\n"

    out += f"\n{'=' * 60}\nReport by CYBER-GUARD-FXA-999 | ashikurfxa-tech\n"

    fname = f"full_profile_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    save_result(fname, out)
    good(f"Full profile report saved → {W}{fname}{RS}")
    pause()

# ─── [09] ABOUT ─────────────────────────────────────────────────

def about():
    header("ABOUT — CYBER-GUARD-FXA-999")
    info_lines = [
        ("Tool Name",    "CYBER-GUARD-FXA-999"),
        ("Version",      "1.0"),
        ("Author",       "AshikurFXA"),
        ("GitHub",       "https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999"),
        ("Language",     "Python 3.8+"),
        ("Platform",     "Termux / Linux / macOS"),
        ("Purpose",      "Educational OSINT & Recon"),
        ("Modules",      "9 (Phone, Gmail, Platform, Username, IP, Domain, Social, Profile, About)"),
        ("License",      "MIT — Free for educational use"),
    ]
    div()
    for label, val in info_lines:
        pline(label, val, C)
    div()
    print(f"\n  {Y}Give the repo a ⭐ on GitHub if this helped you!{RS}\n")
    pause()

# ─── MAIN LOOP ───────────────────────────────────────────────────

ACTION_MAP = {
    "01": phone_osint,
    "1":  phone_osint,
    "02": gmail_osint,
    "2":  gmail_osint,
    "03": platform_checker,
    "3":  platform_checker,
    "04": username_search,
    "4":  username_search,
    "05": ip_tracker,
    "5":  ip_tracker,
    "06": domain_osint,
    "6":  domain_osint,
    "07": social_profile_hunt,
    "7":  social_profile_hunt,
    "08": full_profile_build,
    "8":  full_profile_build,
    "09": about,
    "9":  about,
}

def main():
    clear()
    print(DISCLAIMER)
    input(f"  {Y}[ I agree — Press Enter to continue ]{RS}")

    while True:
        clear()
        print(BANNER)
        print(MENU)
        choice = input(f"  {G}[FXA-999]{RS} {Y}Choose option{RS}: ").strip()

        if choice in ("00", "0"):
            clear()
            print(f"\n  {C}CYBER-GUARD-FXA-999 shutting down. Stay ethical.{RS}\n")
            sys.exit(0)

        if choice in ACTION_MAP:
            ACTION_MAP[choice]()
        else:
            warn("Invalid option. Enter 00-09.")
            time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n  {R}[ CTRL+C — Exiting CYBER-GUARD-FXA-999 ]{RS}\n")
        sys.exit(0)
