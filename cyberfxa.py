
#!/usr/bin/env python3

import argparse
import concurrent.futures
import urllib.request
import urllib.error
import re
import sys
from urllib.parse import quote

VERSION = "2.0.0"

R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
C = "\033[96m"
W = "\033[97m"
B = "\033[1m"
X = "\033[0m"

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
    ("Flickr", "https://www.flickr.com/people/{}"),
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

USER_AGENT = (
    "Mozilla/5.0 (Linux; Android 14) "
    "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
)


def banner():
    print(C + B + r"""
   ██████╗██╗   ██╗██████╗ ███████╗██████╗
  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
  ██║       ╚██╔╝  ██╔══██╗██╔═══╝  ██╔══██╗
  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║
   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝
""" + X)

    print(Y + B + "          CYBER GUARD FXA 999" + X)
    print(W + "          PUBLIC PROFILE CHECKER" + X)
    print(C + "          DEVELOPER: ASHIKUR FXA" + X)
    print(Y + "          VERSION: " + VERSION + X)


def menu():
    print()
    width = 84
    print(C + B + "╔" + "═" * width + "╗" + X)
    print(C + B + "║" + " " * 25 +
          "CYBERFXA MAIN MENU" +
          " " * 40 + "║" + X)
    print(C + B + "╠" + "═" * width + "╣" + X)

    for i in range(10):
        a = i
        b = i + 10
        c = i + 20

        col1 = f"[{a+1:02d}] {PLATFORMS[a][0]}"
        col2 = f"[{b+1:02d}] {PLATFORMS[b][0]}"
        col3 = f"[{c+1:02d}] {PLATFORMS[c][0]}"

        line = f"  {col1:<24}{col2:<24}{col3:<24}"
        print(C + "║" + X + line[:width].ljust(width) +
              C + "║" + X)

    print(C + B + "╠" + "═" * width + "╣" + X)
    print(C + "║" + X +
          "  [00] ALL PLATFORMS" +
          " " * 62 + C + "║" + X)
    print(C + "║" + X +
          "  [99] EXIT" +
          " " * 72 + C + "║" + X)
    print(C + B + "╚" + "═" * width + "╝" + X)

    print()
    print(G + B + "       [+] CHOOSE AN OPTION" + X)


def valid_username(username):
    return bool(
        re.fullmatch(r"[A-Za-z0-9_.-]{1,30}", username)
    )


def check_profile(platform, template, username):
    url = template.format(quote(username, safe=""))

    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT}
    )

    try:
        with urllib.request.urlopen(
            request, timeout=12
        ) as response:

            return platform, "RESPONDS - UNVERIFIED", url

    except urllib.error.HTTPError as error:
        if error.code == 404:
            return platform, "NOT FOUND - HTTP 404", url

        return platform, f"UNKNOWN - HTTP {error.code}", url

    except Exception:
        return platform, "UNKNOWN - NETWORK", url


def scan(username, selected):
    print()
    print(C + "[+] USERNAME: " + username + X)
    print(Y + "[+] CHECKING PUBLIC PROFILE URLS..." + X)
    print()

    results = []

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=4
    ) as executor:

        jobs = [
            executor.submit(
                check_profile,
                name,
                template,
                username
            )
            for name, template in selected
        ]

        for job in concurrent.futures.as_completed(jobs):
            try:
                results.append(job.result())
            except Exception:
                pass

    results.sort(key=lambda item: item[0].lower())

    print("=" * 78)
    print(f"{'PLATFORM':<18}{'STATUS':<28}PROFILE URL")
    print("=" * 78)

    for name, status, url in results:
        color = (
            G if status.startswith("RESPONDS")
            else R if status.startswith("NOT FOUND")
            else Y
        )

        print(
            f"{name:<18}"
            f"{color}{status:<28}{X}"
            f"{url}"
        )

    print("=" * 78)
    print(C + f"[+] CHECKED: {len(results)} PLATFORMS" + X)
    print(Y + "[!] HTTP 200 does not prove an account exists." + X)
    print(Y + "[!] UNKNOWN can mean network restrictions." + X)


def main():
    parser = argparse.ArgumentParser(
        description="CYBERFXA Public Profile Checker"
    )

    parser.add_argument("-u", "--username")
    parser.add_argument("-v", "--version",
                        action="version",
                        version=VERSION)

    args = parser.parse_args()

    banner()

    while True:
        menu()

        choice = input(C + "[+] CHOOSE: " + X).strip()

        if choice == "99":
            print(Y + "\n[+] THANK YOU FOR USING CYBERFXA!" + X)
            break

        if choice == "00":
            selected = PLATFORMS

        elif choice.isdigit() and 1 <= int(choice) <= 30:
            selected = [PLATFORMS[int(choice) - 1]]

        else:
            print(R + "[-] INVALID OPTION. CHOOSE 00-30 OR 99." + X)
            continue

        username = args.username

        if not username:
            username = input(
                C + "[+] ENTER USERNAME: " + X
            ).strip()

        if not valid_username(username):
            print(R + "[-] INVALID USERNAME." + X)
            continue

        print(
            Y + "[!] Only check your own or authorized "
            "public username." + X
        )

        confirm = input(
            C + "[?] CONTINUE? (y/n): " + X
        ).strip().lower()

        if confirm not in ("y", "yes"):
            print(Y + "[!] CANCELLED." + X)
            continue

        scan(username, selected)

        args.username = None

        input(
            Y + "\n[+] Press ENTER to return to MAIN MENU..." + X
        )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(R + "\n[!] EXITED." + X)
        sys.exit(0)
