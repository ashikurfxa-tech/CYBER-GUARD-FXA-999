
#!/usr/bin/env python3
# =====================================================
# CYBERFXA - USER OSINT TRACKER
# Public Profile Discovery Tool
# Version: 1.0.0
# =====================================================

import argparse
import concurrent.futures
import urllib.request
import urllib.error
import re
import sys
import time

VERSION = "1.0.0"

BANNER = r"""
   ____      _               __
  / ___|   _| |__   ___ _ __ / _|_  __
 | |  | | | | '_ \ / _ \ '__| |_| |/ /
 | |__| |_| | |_) |  __/ |  |  _|   <
  \____\__, |_.__/ \___|_|  |_| |_|\_\
       |___/

       CYBERFXA USER OSINT TRACKER
             Version 1.0.0
"""

# Public profile URL templates.
# Only checks publicly accessible profile pages.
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

USER_AGENT = (
    "Mozilla/5.0 (compatible; Cyberfxa/1.0; "
    "+https://github.com/)"
)


def valid_username(username):
    return bool(
        re.fullmatch(r"[A-Za-z0-9_.-]{1,30}", username)
    )


def check_profile(platform, url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT}
    )

    try:
        with urllib.request.urlopen(
            request, timeout=10
        ) as response:
            status = response.status

            if status == 200:
                return platform, "FOUND", url

            return platform, "UNKNOWN", url

    except urllib.error.HTTPError as error:
        if error.code == 404:
            return platform, "NOT FOUND", url

        return platform, "UNKNOWN", url

    except (
        urllib.error.URLError,
        TimeoutError,
        OSError
    ):
        return platform, "UNKNOWN", url


def scan_username(username):
    print(f"\n[+] Target Username: {username}")
    print("[+] Searching public profile URLs...\n")

    results = []

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=4
    ) as executor:

        tasks = {
            executor.submit(
                check_profile,
                platform,
                template.format(username)
            ): platform
            for platform, template in SITES.items()
        }

        for task in concurrent.futures.as_completed(tasks):
            try:
                results.append(task.result())
            except Exception:
                platform = tasks[task]
                results.append(
                    (platform, "UNKNOWN", "")
                )

    results.sort()

    found = 0

    print("=" * 65)
    print(f"{'PLATFORM':<15} {'STATUS':<15} PROFILE")
    print("=" * 65)

    for platform, status, url in results:
        print(f"{platform:<15} {status:<15} {url}")

        if status == "FOUND":
            found += 1

    print("=" * 65)
    print(f"\n[+] Profiles responding: {found}")
    print("[!] FOUND means HTTP 200, not verified identity.")
    print("[!] UNKNOWN means the platform did not provide")
    print("    a reliable availability response.")


def main():
    parser = argparse.ArgumentParser(
        description="Cyberfxa Public Profile Discovery"
    )

    parser.add_argument(
        "-u", "--username",
        help="Username to search"
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"Cyberfxa {VERSION}"
    )

    args = parser.parse_args()

    print(BANNER)

    username = args.username

    if not username:
        username = input("[?] Enter Username: ").strip()

    if not valid_username(username):
        print("[-] Invalid username.")
        sys.exit(1)

    try:
        scan_username(username)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted.")
        sys.exit(0)


if __name__ == "__main__":
    main()
