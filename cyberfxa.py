#!/usr/bin/env python3

import os
import re
import sys
import shutil
import subprocess
import urllib.request
from urllib.parse import quote_plus, unquote, urlparse, parse_qs

# ==========================================
#             CYBERFXA 999
# ==========================================

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"

PLATFORMS = [
    ("Facebook", "facebook.com"),
    ("Instagram", "instagram.com"),
    ("TikTok", "tiktok.com"),
    ("X / Twitter", "x.com"),
    ("GitHub", "github.com"),
    ("Reddit", "reddit.com"),
    ("Pinterest", "pinterest.com"),
    ("Twitch", "twitch.tv"),
    ("YouTube", "youtube.com"),
    ("Telegram", "t.me"),

    ("Snapchat", "snapchat.com"),
    ("Medium", "medium.com"),
    ("Steam", "steamcommunity.com"),
    ("SoundCloud", "soundcloud.com"),
    ("Vimeo", "vimeo.com"),
    ("Behance", "behance.net"),
    ("Dribbble", "dribbble.com"),
    ("DeviantArt", "deviantart.com"),
    ("Flickr", "flickr.com"),
    ("Keybase", "keybase.io"),

    ("Patreon", "patreon.com"),
    ("About.me", "about.me"),
    ("Kaggle", "kaggle.com"),
    ("Replit", "replit.com"),
    ("CodePen", "codepen.io"),
    ("Product Hunt", "producthunt.com"),
    ("Hacker News", "news.ycombinator.com"),
    ("WordPress", "wordpress.com"),
    ("Linktree", "linktr.ee"),
    ("Mixcloud", "mixcloud.com"),
]


# ==========================================
#                 DESIGN
# ==========================================

def clear():
    os.system("clear")


def width():
    return max(76, min(shutil.get_terminal_size((80, 24)).columns, 100))


def border(char="═"):
    print(CYAN + char * width() + RESET)


def center(text):
    print(WHITE + BOLD + text.center(width()) + RESET)


def banner():
    clear()

    print(CYAN + BOLD + r"""
 ██████╗██╗   ██╗██████╗ ███████╗██████╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗
╚██████╗   ██║   ██████╔╝███████╗██║  ██║
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝
""" + RESET)

    center("C Y B E R F X A   9 9 9")
    print()
    print(MAGENTA + BOLD +
          "       PUBLIC PROFILE SEARCH SYSTEM" + RESET)
    print(YELLOW + "          DEVELOPER : ASHIKUR FXA" + RESET)
    print()
    border()


# ==========================================
#               MAIN MENU
# ==========================================

def show_menu():
    print()
    center("◆  MAIN CONTROL PANEL  ◆")
    border()

    for row in range(10):
        first = row
        second = row + 10
        third = row + 20

        a = f"[{first + 1:02d}] {PLATFORMS[first][0]}"
        b = f"[{second + 1:02d}] {PLATFORMS[second][0]}"
        c = f"[{third + 1:02d}] {PLATFORMS[third][0]}"

        print(
            f"  {GREEN}{BOLD}{a:<24}{RESET}"
            f"  {CYAN}{BOLD}{b:<24}{RESET}"
            f"  {YELLOW}{BOLD}{c}{RESET}"
        )

    border()
    print()
    print(MAGENTA + BOLD + "  [00]  ALL PLATFORMS" + RESET)
    print(RED + BOLD + "  [99]  EXIT APPLICATION" + RESET)
    border()


# ==========================================
#             USERNAME INPUT
# ==========================================

def get_username():
    print()
    border("-")
    username = input(
        CYAN + BOLD + "  ENTER USERNAME / NAME  » " + RESET
    ).strip().lstrip("@")

    if not username or len(username) > 60:
        print(RED + "\n  [!] Invalid input." + RESET)
        input("\n  Press Enter to return...")
        return None

    return username


# ==========================================
#          LIVE PROFILE EXTRACTOR
# ==========================================

def fetch_live_profiles(domain, username, max_results=30):
    """সার্চ ইঞ্জিন থেকে সরাসরি ২০-৩০টি পাবলিক প্রোফাইল লিংক সংগ্রহ করে"""
    found_links = []
    seen_urls = set()

    # সরাসরি প্রোফাইল লিংক প্রথমে যুক্ত করা হচ্ছে
    direct_url = f"https://{domain}/{username}"
    found_links.append((f"Direct Profile ({username})", direct_url))
    seen_urls.add(direct_url.lower())

    query = f'site:{domain} "{username}"'
    search_url = f"https://duckduckgo.com{quote_plus(query)}"

    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 13; Mobile) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Mobile Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
    }

    try:
        req = urllib.request.Request(search_url, headers=headers)
        with urllib.request.urlopen(req, timeout=12) as response:
            html = response.read().decode("utf-8", errors="ignore")

        # সার্চ রেজাল্ট থেকে লিংক এবং টাইটেল এক্সট্র্যাক্ট করা
        results_blocks = re.findall(
            r'<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>',
            html,
            re.DOTALL
        )

        for raw_href, raw_title in results_blocks:
            # DuckDuckGo redirect URL থেকে আসল URL বের করা
            actual_url = raw_href
            if "uddg=" in raw_href:
                parsed = parse_qs(urlparse(raw_href).query)
                if "uddg" in parsed:
                    actual_url = unquote(parsed["uddg"][0])

            # HTML ট্যাগ পরিষ্কার করে টাইটেল বের করা
            clean_title = re.sub(r"<[^>]+>", "", raw_title).strip()
            if not clean_title:
                clean_title = domain

            # অপ্রয়োজনীয় সার্চ বা লগইন পেজ বাদ দিয়ে আসল প্রোফাইল ফিল্টার করা
            if domain in actual_url and actual_url.startswith("http"):
                norm_url = actual_url.rstrip("/").lower()
                if norm_url not in seen_urls and "/search" not in norm_url and "/login" not in norm_url:
                    seen_urls.add(norm_url)
                    found_links.append((clean_title, actual_url))

            if len(found_links) >= max_results:
                break

    except Exception:
        pass

    return found_links


def open_link(url):
    try:
        subprocess.run(
            ["termux-open-url", url],
            check=False,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except FileNotFoundError:
        print(YELLOW + "\n  [!] termux-open-url is unavailable." + RESET)
        print(WHITE + "  Copy the URL and open it in your browser." + RESET)


def search(selected):
    banner()

    center("◆  PUBLIC SEARCH MODULE  ◆")
    border()

    username = get_username()

    if not username:
        return

    print()
    print(YELLOW + BOLD +
          "  AUTHORIZATION NOTICE" + RESET)
    print(WHITE +
          "  Search only usernames you own or are authorized to check."
          + RESET)

    confirm = input(
        CYAN + "\n  Continue? [y/n] » " + RESET
    ).strip().lower()

    if confirm != "y":
        print(RED + "\n  Search cancelled." + RESET)
        input("\n  Press Enter...")
        return

    print(YELLOW + f"\n  [*] Scanning public profiles for '{username}'... Please wait...\n" + RESET)

    all_results = []

    # যদি সিঙ্গেল প্ল্যাটফর্ম বাছাই করা হয় তবে ৩০টি পর্যন্ত রেজাল্ট খুঁজবে, আর All দিলে প্রতি সাইট থেকে ৫টি করে
    limit_per_site = 30 if len(selected) == 1 else 5

    for name, domain in selected:
        profiles = fetch_live_profiles(domain, username, max_results=limit_per_site)
        for title, url in profiles:
            all_results.append((name, title, url))

    print()
    border()
    center("◆  FOUND PUBLIC PROFILES  ◆")
    border()

    if not all_results:
        print(RED + "\n  [!] No public profiles found." + RESET)
    else:
        for number, (platform_name, title, url) in enumerate(all_results, start=1):
            print()
            print(
                GREEN + BOLD +
                f"  [{number:02d}]  {platform_name} — {WHITE}{title[:45]}" + RESET
            )
            print("        " + CYAN + url + RESET)

    print()
    border()
    print(
        WHITE + BOLD +
        f"  TOTAL PROFILES FOUND : {len(all_results):02d}" + RESET
    )
    border()

    print(YELLOW +
          "\n  NOTE: Public search results may include similar names." + RESET)
    print(WHITE +
          "  A matching username does not prove someone's identity." + RESET)

    while True:
        print()
        choice = input(
            CYAN + "  OPEN PROFILE LINK NUMBER (0 = BACK) » " + RESET
        ).strip()

        if choice == "0":
            break

        if choice.isdigit() and 1 <= int(choice) <= len(all_results):
            selected_url = all_results[int(choice) - 1][2]
            print(GREEN + "\n  Opening browser..." + RESET)
            open_link(selected_url)
        else:
            print(RED + "  Invalid number. Try again." + RESET)


# ==========================================
#                APPLICATION
# ==========================================

def main():
    while True:
        banner()
        show_menu()

        choice = input(
            CYAN + BOLD +
            "\n  [+] CHOOSE AN OPTION » " + RESET
        ).strip()

        if choice == "99":
            print(RED + "\n  CYBERFXA CLOSED. GOODBYE!" + RESET)
            sys.exit(0)

        elif choice == "00":
            search(PLATFORMS)

        elif choice.isdigit() and 1 <= int(choice) <= 30:
            search([PLATFORMS[int(choice) - 1]])

        else:
            print(RED + "\n  [!] INVALID SELECTION." + RESET)
            input("  Press Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(RED + "\n\n  [!] APPLICATION STOPPED." + RESET)
        sys.exit(0)
