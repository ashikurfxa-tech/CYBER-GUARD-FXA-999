
import os
import re
import sys
import time
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import quote

# CYBERFXA - Public Profile URL Checker
# Only for your own or authorized usernames.

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
WHITE = "\033[97m"
MAGENTA = "\033[95m"

TIMEOUT = 10
MAX_WORKERS = 5

PLATFORMS = [
    ("Facebook", "https://www.facebook.com/{}"),
    ("Instagram", "https://www.instagram.com/{}/"),
    ("TikTok", "https://www.tiktok.com/@{}"),
    ("X / Twitter", "https://x.com/{}"),
    ("GitHub", "https://github.com/{}"),
    ("Reddit", "https://www.reddit.com/user/{}/"),
    ("Pinterest", "https://www.pinterest.com/{}/"),
    ("Twitch", "https://www.twitch.tv/{}"),
    ("YouTube", "https://www.youtube.com/@{}"),
    ("Telegram", "https://t.me/{}"),

    ("Snapchat", "https://www.snapchat.com/add/{}"),
    ("Medium", "https://medium.com/@{}"),
    ("Steam", "https://steamcommunity.com/id/{}"),
    ("SoundCloud", "https://soundcloud.com/{}"),
    ("Vimeo", "https://vimeo.com/{}"),
    ("Behance", "https://www.behance.net/{}"),
    ("Dribbble", "https://dribbble.com/{}"),
    ("DeviantArt", "https://www.deviantart.com/{}"),
    ("Flickr", "https://www.flickr.com/people/{}/"),
    ("Keybase", "https://keybase.io/{}"),

    ("Patreon", "https://www.patreon.com/{}"),
    ("About.me", "https://about.me/{}"),
    ("Kaggle", "https://www.kaggle.com/{}"),
    ("Replit", "https://replit.com/@{}"),
    ("CodePen", "https://codepen.io/{}"),
    ("Product Hunt", "https://www.producthunt.com/@{}"),
    ("Hacker News", "https://news.ycombinator.com/user?id={}"),
    ("WordPress", "https://wordpress.com/{}"),
    ("Linktree", "https://linktr.ee/{}"),
    ("Mixcloud", "https://www.mixcloud.com/{}/"),
]


def clear():
    os.system("clear")


def line(char="─", width=76):
    print(CYAN + char * width + RESET)


def banner():
    clear()
    print(CYAN + BOLD)
    print(r"""
   ██████╗██╗   ██╗██████╗ ███████╗██████╗
  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗
  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║
   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝
""")
    print(WHITE + BOLD + "              C Y B E R F X A   9 9 9" + RESET)
    print(MAGENTA + "          PUBLIC USERNAME PROFILE CHECKER" + RESET)
    print(YELLOW + "                 DEVELOPER: ASHIKUR FXA" + RESET)
    line()


def make_menu():
    print(CYAN + BOLD + "  SELECT A PLATFORM" + RESET)
    line()

    # Three columns, each containing exactly ten sequential numbers.
    for row in range(10):
        a = row
        b = row + 10
        c = row + 20

        left = f"[{a + 1:02d}] {PLATFORMS[a][0]}"
        middle = f"[{b + 1:02d}] {PLATFORMS[b][0]}"
        right = f"[{c + 1:02d}] {PLATFORMS[c][0]}"

        print(
            f"  {GREEN}{left:<23}{RESET}"
            f"{CYAN}{middle:<23}{RESET}"
            f"{YELLOW}{right}{RESET}"
        )

    line()
    print(f"  {MAGENTA}[00] ALL PLATFORMS{RESET}")
    print(f"  {RED}[99] EXIT{RESET}")
    line()


def check_profile(item, username):
    name, template = item
    url = template.format(quote(username, safe=""))

    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; CYBERFXA/1.0)"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=TIMEOUT,
            allow_redirects=True,
        )

        # HTTP status alone cannot reliably confirm a profile.
        if response.status_code == 404:
            return name, "UNKNOWN", url

        if response.status_code == 200:
            return name, "REVIEW", url

        return name, "UNKNOWN", url

    except requests.RequestException:
        return name, "UNKNOWN", url


def scan(selected):
    username = input(
        f"\n{CYAN}[?] Enter username: {RESET}"
    ).strip().lstrip("@")

    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,50}", username):
        print(RED + "\n[!] Invalid username format." + RESET)
        input("\nPress Enter to continue...")
        return

    print(YELLOW + "\n[!] Authorization confirmation" + RESET)
    print(WHITE + "Only check your own username or one you are authorized to check." + RESET)
    confirm = input(f"{CYAN}[?] Continue? (y/n): {RESET}").strip().lower()

    if confirm != "y":
        print(YELLOW + "\n[!] Scan cancelled." + RESET)
        time.sleep(1)
        return

    print(CYAN + f"\n[+] Checking public profile URLs for: {username}" + RESET)
    line()

    results = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = [
            executor.submit(check_profile, item, username)
            for item in selected
        ]

        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            print(f"{BLUE}[*] Checked: {result[0]}{RESET}")

    line()
    print(WHITE + BOLD + "                 SCAN RESULTS" + RESET)
    line()

    # Keep the original menu order in the results.
    order = {item[0]: i for i, item in enumerate(PLATFORMS)}
    results.sort(key=lambda x: order.get(x[0], 999))

    for name, status, url in results:
        if status == "REVIEW":
            label = YELLOW + "REVIEW" + RESET
        else:
            label = MAGENTA + "UNKNOWN" + RESET

        print(f"  {WHITE}{name:<18}{RESET} {label}")
        print(f"  {CYAN}{url}{RESET}")

    line()
    print(YELLOW + "NOTE: REVIEW means the URL responded with HTTP 200." + RESET)
    print(YELLOW + "It does NOT prove that the account exists." + RESET)
    print(YELLOW + "UNKNOWN means the result could not be verified." + RESET)
    print(WHITE + "The same username on two sites does not prove the same person." + RESET)
    line()
    input("\nPress Enter to return to main menu...")


def main():
    while True:
        banner()
        make_menu()

        choice = input(
            f"\n{GREEN}[+] Choose an option: {RESET}"
        ).strip()

        if choice == "99":
            print(YELLOW + "\nGoodbye!" + RESET)
            break

        if choice == "00":
            selected = PLATFORMS

        elif choice.isdigit() and 1 <= int(choice) <= 30:
            selected = [PLATFORMS[int(choice) - 1]]

        else:
            print(RED + "\n[!] Invalid selection." + RESET)
            time.sleep(1)
            continue

        scan(selected)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(RED + "\n\n[!] Program stopped." + RESET)
        sys.exit(0)
