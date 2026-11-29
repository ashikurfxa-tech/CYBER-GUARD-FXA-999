
#!/usr/bin/env python3

import os
import re
import sys
import shutil
import subprocess
from urllib.parse import quote_plus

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

    # Three columns, ten sequential rows.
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
        CYAN + BOLD + "  ENTER USERNAME  » " + RESET
    ).strip().lstrip("@")

    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,50}", username):
        print(RED + "\n  [!] Invalid username format." + RESET)
        input("\n  Press Enter to return...")
        return None

    return username


# ==========================================
#              SEARCH ENGINE
# ==========================================

def make_search_url(domain, username):
    query = f"site:{domain} {username}"
    return "https://www.google.com/search?q=" + quote_plus(query)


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

    results = []

    for name, domain in selected:
        url = make_search_url(domain, username)
        results.append((name, url))

    print()
    border()
    center("◆  SEARCH LINKS ◆")
    border()

    for number, (name, url) in enumerate(results, start=1):
        print()
        print(
            GREEN + BOLD +
            f"  [{number:02d}]  {name}" + RESET
        )
        print("  " + CYAN + url + RESET)

    print()
    border()
    print(
        WHITE + BOLD +
        f"  TOTAL PLATFORMS : {len(results):02d}" + RESET
    )
    border()

    print(YELLOW +
          "\n  NOTE: These are public search-engine links." + RESET)
    print(YELLOW +
          "  They do not guarantee that every account will appear." + RESET)
    print(WHITE +
          "  A matching username does not prove someone's identity." + RESET)

    while True:
        print()
        choice = input(
            CYAN + "  OPEN SEARCH LINK NUMBER (0 = BACK) » " + RESET
        ).strip()

        if choice == "0":
            break

        if choice.isdigit() and 1 <= int(choice) <= len(results):
            selected_url = results[int(choice) - 1][1]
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
