
#!/usr/bin/env python3

# ==========================================
# CYBERFXA - PUBLIC PROFILE URL CHECKER
# Version: 1.1.0
# Developer: ASHIKUR FXA
# ==========================================

import argparse
import concurrent.futures
import urllib.request
import urllib.error
import re
import sys
from urllib.parse import quote

VERSION = "1.1.0"

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
BOLD = "\033[1m"

SITES = {
    "GitHub": "https://github.com/{}",
    "Instagram": "https://www.instagram.com/{}/",
    "TikTok": "https://www.tiktok.com/@{}",
    "Reddit": "https://www.reddit.com/user/{}/",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Medium": "https://medium.com/@{}",
    "Twitch": "https://www.twitch.tv/{}",
    "SoundCloud": "https://soundcloud.com/{}",
    "GitLab": "https://gitlab.com/{}",
    "Codeberg": "https://codeberg.org/{}",
}

BANNER = f"""
{CYAN}{BOLD}
 ██████╗██╗   ██╗██████╗ ███████╗██████╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
██║       ╚██╔╝  ██╔══██╗██╔═══╝  ██╔══██╗
╚██████╗   ██║   ██████╔╝███████╗██║  ██║
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝
{RESET}
       CYBERFXA PUBLIC PROFILE CHECKER
             VERSION {VERSION}
          DEVELOPER: ASHIKUR FXA
"""

USER_AGENT = (
    "Mozilla/5.0 (Linux; Android 14) "
    "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"
)


def valid_username(username):
    return bool(
        re.fullmatch(r"[A-Za-z0-9_.-]{1,30}", username)
    )


def check_profile(platform, template, username):
    url = template.format(quote(username, safe=""))

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml"
        }
    )

    try:
        with urllib.request.urlopen(
            request, timeout=12
        ) as response:
            status = response.status

            if status == 200:
                return platform, "RESPONDS (UNVERIFIED)", url

            return platform, "UNKNOWN", url

    except urllib.error.HTTPError as error:
        if error.code == 404:
            return platform, "NOT FOUND (HTTP 404)", url

        return platform, f"UNKNOWN (HTTP {error.code})", url

    except (urllib.error.URLError, TimeoutError, OSError):
        return platform, "UNKNOWN (NETWORK)", url


def scan_username(username):
    print(f"\n{CYAN}[+] Username: {username}{RESET}")
    print(f"{YELLOW}[+] Checking public profile URLs...{RESET}\n")

    results = []

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=4
    ) as executor:

        tasks = [
            executor.submit(
                check_profile,
                platform,
                template,
                username
            )
            for platform, template in SITES.items()
        ]

        for task in concurrent.futures.as_completed(tasks):
            try:
                results.append(task.result())
            except Exception:
                continue

    results.sort()

    print("=" * 78)
    print(f"{'PLATFORM':<15} {'STATUS':<32} PROFILE")
    print("=" * 78)

    for platform, status, url in results:
        if status.startswith("RESPONDS"):
            color = GREEN
        elif status.startswith("NOT FOUND"):
            color = RED
        else:
            color = YELLOW

        print(
            f"{platform:<15} "
            f"{color}{status:<32}{RESET} "
            f"{url}"
        )

    print("=" * 78)
    print(f"\n{CYAN}[+] Checked: {len(results)} platforms{RESET}")
    print(
        f"{YELLOW}[!] HTTP 200 does not confirm an account "
        f"or its owner.{RESET}"
    )
    print(
        f"{YELLOW}[!] UNKNOWN may mean blocking, timeout, "
        f"or network restrictions.{RESET}"
    )


def main():
    parser = argparse.ArgumentParser(
        description="CYBERFXA Public Profile URL Checker"
    )

    parser.add_argument(
        "-u", "--username",
        help="Username to check"
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"CYBERFXA {VERSION}"
    )

    args = parser.parse_args()

    print(BANNER)

    username = args.username

    if not username:
        username = input(
            f"{CYAN}[?] Enter Username: {RESET}"
        ).strip()

    if not valid_username(username):
        print(f"{RED}[-] Invalid username.{RESET}")
        sys.exit(1)

    print(
        f"\n{YELLOW}[!] Use only your own username "
        f"or one you have permission to check.{RESET}"
    )

    consent = input(
        f"{CYAN}[?] Continue? (y/n): {RESET}"
    ).strip().lower()

    if consent not in ("y", "yes"):
        print(f"{RED}[-] Cancelled.{RESET}")
        return

    try:
        scan_username(username)
    except KeyboardInterrupt:
        print(f"\n{RED}[!] Interrupted.{RESET}")
        sys.exit(0)


if __name__ == "__main__":
    main()
