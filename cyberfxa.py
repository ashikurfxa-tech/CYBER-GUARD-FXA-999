#!/usr/bin/env python3
# ============================================================
# CYBERFXA - CYBER GUARD FXA 999
# Public Profile Username Checker
# Developer: ASHIKUR FXA
# Platform: Termux / Linux
# ============================================================

import os
import sys
import time
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import quote, urlencode

try:
    import requests
except ImportError:
    print("[-] requests is not installed.")
    print("[+] Install: pip install requests")
    sys.exit(1)


# -------------------- COLORS --------------------

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
WHITE = "\033[97m"
BOLD = "\033[1m"


# -------------------- CONFIGURATION --------------------

DEVELOPER = "ASHIKUR FXA"
TOOL_NAME = "CYBERFXA"
TIMEOUT = 12
MAX_WORKERS = 5

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Linux; Android 14) "
        "AppleWebKit/537.36 Chrome/120.0.0.0 "
        "Mobile Safari/537.36"
    )
}


# -------------------- PLATFORMS --------------------

PLATFORMS = [
    ("Facebook", "https://www.facebook.com/{u}"),
    ("Instagram", "https://www.instagram.com/{u}/"),
    ("TikTok", "https://www.tiktok.com/@{u}"),
    ("YouTube", "https://www.youtube.com/@{u}"),
    ("Twitter/X", "https://x.com/{u}"),
    ("GitHub", "https://github.com/{u}"),
    ("Reddit", "https://www.reddit.com/user/{u}/"),
    ("Pinterest", "https://www.pinterest.com/{u}/"),
    ("LinkedIn", "https://www.linkedin.com/in/{u}/"),
    ("Snapchat", "https://www.snapchat.com/add/{u}"),
    ("Telegram", "https://t.me/{u}"),
    ("Medium", "https://medium.com/@{u}"),
    ("Twitch", "https://www.twitch.tv/{u}"),
    ("SoundCloud", "https://soundcloud.com/{u}"),
    ("GitLab", "https://gitlab.com/{u}"),
    ("Codeberg", "https://codeberg.org/{u}"),
    ("Behance", "https://www.behance.net/{u}"),
    ("Dribbble", "https://dribbble.com/{u}"),
    ("Vimeo", "https://vimeo.com/{u}"),
    ("Flickr", "https://www.flickr.com/people/{u}/"),
    ("Spotify", "https://open.spotify.com/user/{u}"),
    ("Roblox", "https://www.roblox.com/search/users?keyword={u}"),
    ("Steam", "https://steamcommunity.com/id/{u}"),
    ("Patreon", "https://www.patreon.com/{u}"),
    ("Linktree", "https://linktr.ee/{u}"),
    ("Quora", "https://www.quora.com/profile/{u}"),
    ("Wattpad", "https://www.wattpad.com/user/{u}"),
    ("DeviantArt", "https://www.deviantart.com/{u}"),
    ("Bitbucket", "https://bitbucket.org/{u}/"),
    ("About.me", "https://about.me/{u}"),
]


# -------------------- TERMINAL --------------------

def clear_screen():
    os.system("clear" if os.name != "nt" else "cls")


def banner():
    print(CYAN + BOLD + r"""
   ____ __   __ ____  _____ ____  _____ _  __
  / ___|\ \ / /| __ )| ____|  _ \| ____| |/ /
 | |     \ V / |  _ \|  _| | |_) |  _| | ' /
 | |___   | |  | |_) | |___|  _ <| |___| . \
  \____|  |_|  |____/|_____|_| \_\_____|_|\_\
""" + RESET)

    print(GREEN + "       CYBER GUARD FXA 999" + RESET)
    print(YELLOW + "       PUBLIC PROFILE CHECKER" + RESET)
    print(WHITE + "       Developer: " + CYAN + DEVELOPER + RESET)
    print(CYAN + "  " + "═" * 65 + RESET)


# -------------------- PLATFORM MENU --------------------

def show_platforms():
    print()
    print(CYAN + BOLD + "  AVAILABLE PLATFORMS" + RESET)
    print(CYAN + "  " + "─" * 65 + RESET)

    columns = [PLATFORMS[0:10],
               PLATFORMS[10:20],
               PLATFORMS[20:30]]

    for row in range(10):
        line = ""

        for column in columns:
            name, _ = column[row]
            index = PLATFORMS.index(column[row]) + 1

            item = (
                YELLOW + f"[{index:02d}] " +
                GREEN + name
            )

            line += item + RESET
            line += " " * max(2, 25 - len(name))

        print("  " + line)

    print(CYAN + "  " + "─" * 65 + RESET)
    print(GREEN + "  [00] " + WHITE + "All Platforms (Scan All)" + RESET)
    print(RED + "  [99] " + WHITE + "Exit" + RESET)
    print(CYAN + "  " + "═" * 65 + RESET)


# -------------------- LOADING ANIMATION --------------------

def loading(message="Checking public profiles"):
    symbols = ["|", "/", "-", "\\"]

    for i in range(12):
        sys.stdout.write(
            "\r" + CYAN + "[+] " + WHITE +
            message + " " + YELLOW +
            symbols[i % len(symbols)] + RESET
        )
        sys.stdout.flush()
        time.sleep(0.12)

    sys.stdout.write("\r" + " " * 75 + "\r")
    sys.stdout.flush()


# -------------------- PROFILE CHECKER --------------------

def check_profile(platform):
    name, template = platform

    username = quote(TARGET_USERNAME, safe="")
    url = template.format(u=username)

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=TIMEOUT,
            allow_redirects=True,
            stream=True
        )

        status = response.status_code
        final_url = response.url
        response.close()

        if status == 200:
            return {
                "platform": name,
                "status": "FOUND",
                "url": final_url
            }

        elif status == 404:
            return {
                "platform": name,
                "status": "NOT FOUND",
                "url": url
            }

        else:
            return {
                "platform": name,
                "status": "UNKNOWN",
                "url": url,
                "code": status
            }

    except requests.exceptions.Timeout:
        return {
            "platform": name,
            "status": "UNKNOWN",
            "url": url,
            "error": "Timeout"
        }

    except requests.exceptions.RequestException:
        return {
            "platform": name,
            "status": "UNKNOWN",
            "url": url,
            "error": "Connection error"
        }


# -------------------- RESULTS --------------------

def show_result(result):
    name = result["platform"]
    status = result["status"]

    if status == "FOUND":
        print(
            GREEN + "[FOUND] " +
            WHITE + name +
            RESET
        )
        print(CYAN + "         " + result["url"] + RESET)

    elif status == "NOT FOUND":
        print(
            RED + "[NOT FOUND] " +
            WHITE + name +
            RESET
        )

    else:
        detail = result.get("error", result.get("code", "Unavailable"))

        print(
            YELLOW + "[UNKNOWN] " +
            WHITE + name +
            YELLOW + f" ({detail})" +
            RESET
        )


# -------------------- SCAN ENGINE --------------------

def run_scan(platforms):
    global TARGET_USERNAME

    print()
    print(CYAN + "  Target Username: " + WHITE + TARGET_USERNAME)
    print(CYAN + "  Platforms: " + WHITE + str(len(platforms)))
    print(CYAN + "  " + "─" * 55 + RESET)
    print()

    results = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = [
            executor.submit(check_profile, platform)
            for platform in platforms
        ]

        stop_animation = threading.Event()

        def animate():
            symbols = ["|", "/", "-", "\\"]
            i = 0

            while not stop_animation.is_set():
                sys.stdout.write(
                    "\r" + CYAN +
                    "[+] Checking public profile URLs " +
                    YELLOW + symbols[i % 4] + RESET
                )
                sys.stdout.flush()
                i += 1
                stop_animation.wait(0.15)

            sys.stdout.write("\r" + " " * 70 + "\r")
            sys.stdout.flush()

        animation_thread = threading.Thread(target=animate)
        animation_thread.start()

        try:
            for future in as_completed(futures):
                results.append(future.result())
        finally:
            stop_animation.set()
            animation_thread.join()

    results.sort(
        key=lambda item: next(
            i for i, platform in enumerate(PLATFORMS)
            if platform[0] == item["platform"]
        )
    )

    print()
    print(CYAN + BOLD + "  SCAN RESULTS" + RESET)
    print(CYAN + "  " + "─" * 55 + RESET)

    for result in results:
        show_result(result)

    found = sum(r["status"] == "FOUND" for r in results)
    missing = sum(r["status"] == "NOT FOUND" for r in results)
    unknown = sum(r["status"] == "UNKNOWN" for r in results)

    print()
    print(CYAN + "  " + "─" * 55 + RESET)
    print(GREEN + f"  FOUND     : {found}" + RESET)
    print(RED + f"  NOT FOUND : {missing}" + RESET)
    print(YELLOW + f"  UNKNOWN   : {unknown}" + RESET)
    print(CYAN + "  " + "─" * 55 + RESET)

    print()
    print(YELLOW + "  Note: HTTP results do not verify account ownership.")
    print("  Some platforms may block or redirect automated requests." + RESET)


# -------------------- MAIN MENU --------------------

def main():
    global TARGET_USERNAME

    while True:
        clear_screen()
        banner()
        show_platforms()

        try:
            choice = input(
                CYAN + "\n[+] Choose an option: " + WHITE
            ).strip()

        except (KeyboardInterrupt, EOFError):
            print(RED + "\n[!] Exiting CYBERFXA." + RESET)
            break

        if choice == "99":
            print(GREEN + "\n[+] Thanks for using CYBERFXA!" + RESET)
            break

        if choice == "00":
            selected = PLATFORMS

        elif choice.isdigit() and 1 <= int(choice) <= 30:
            selected = [PLATFORMS[int(choice) - 1]]

        else:
            print(RED + "\n[-] Invalid option. Try again." + RESET)
            time.sleep(1.5)
            continue

        loading("Preparing checker")

        print()
        try:
            TARGET_USERNAME = input(
                YELLOW + "[?] Enter Target Username: " + WHITE
            ).strip()

        except (KeyboardInterrupt, EOFError):
            continue

        if (
            not TARGET_USERNAME
            or len(TARGET_USERNAME) > 100
            or "/" in TARGET_USERNAME
            or "\\" in TARGET_USERNAME
            or any(ord(c) < 32 for c in TARGET_USERNAME)
        ):
            print(RED + "\n[-] Invalid username." + RESET)
            time.sleep(1.5)
            continue

        run_scan(selected)

        try:
            input(
                CYAN + "\n[+] Press ENTER to return to main menu..." +
                RESET
            )
        except (KeyboardInterrupt, EOFError):
            pass


# -------------------- START --------------------

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(RED + "\n[!] Program interrupted." + RESET)
        sys.exit(0)
