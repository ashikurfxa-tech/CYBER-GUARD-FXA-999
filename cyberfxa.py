
#!/usr/bin/env python3
# CYBERFXA - CYBER GUARD FXA 999
# Developer: RAKIB
# Version: 3.0.0

import os
import re
import sys
import shutil
from urllib.parse import quote

VERSION = "3.0.0"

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


def clear():
    os.system("clear")


def banner():
    print(C + B + r"""
   ██████╗██╗   ██╗██████╗ ███████╗██████╗
  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
  ██║       ╚██╔╝  ██╔══██╗██╔═══╝  ██╔══██╗
  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║
   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝
""" + X)

    print(Y + B + "              CYBER GUARD FXA 999" + X)
    print(W + "           PUBLIC PROFILE CHECKER" + X)
    print(C + "                DEVELOPER: RAKIB" + X)
    print(Y + "                  VERSION " + VERSION + X)


def draw_menu():
    width = 88

    print(C + B + "\n╔" + "═" * width + "╗" + X)

    title = "CYBERFXA MAIN MENU"
    print(C + "║" + X + title.center(width) + C + "║" + X)

    print(C + B + "╠" + "═" * width + "╣" + X)

    for i in range(10):
        first = f"[{i+1:02d}] {PLATFORMS[i][0]}"
        second = f"[{i+11:02d}] {PLATFORMS[i+10][0]}"
        third = f"[{i+21:02d}] {PLATFORMS[i+20][0]}"

        line = f" {first:<25} {second:<25} {third:<25}"
        print(C + "║" + X + line.ljust(width) + C + "║" + X)

    print(C + B + "╠" + "═" * width + "╣" + X)

    bottom = " [00] ALL PLATFORMS"
    right = "[99] EXIT"

    print(
        C + "║" + X +
        bottom.ljust(width - len(right)) +
        right +
        C + "║" + X
    )

    print(C + B + "╚" + "═" * width + "╝" + X)


def valid_username(username):
    return bool(
        re.fullmatch(r"[A-Za-z0-9_.-]{1,50}", username)
    )


def generate_links(username, selected):
    encoded = quote(username, safe="._-")

    print()
    print(G + B + "========== PROFILE LINK RESULTS ==========" + X)
    print(Y + "USERNAME: " + W + username + X)
    print()

    for name, template in selected:
        url = template.format(encoded)

        print(G + "[+] " + name + X)
        print(C + url + X)
        print()

    print(Y + "-" * 55 + X)
    print(Y + "[!] These are possible profile URLs." + X)
    print(Y + "[!] Account existence is not verified." + X)
    print(Y + "[!] Check only public profiles you are authorized to view." + X)


def main():
    while True:
        clear()
        banner()
        draw_menu()

        print()
        choice = input(
            G + B + "       [+] ENTER OPTION: " + X
        ).strip()

        if choice == "99":
            print(Y + "\nTHANK YOU FOR USING CYBERFXA!" + X)
            break

        if choice == "00":
            selected = PLATFORMS

        elif choice.isdigit() and 1 <= int(choice) <= 30:
            selected = [PLATFORMS[int(choice) - 1]]

        else:
            print(R + "[-] INVALID OPTION!" + X)
            input("Press ENTER to continue...")
            continue

        print()
        username = input(
            G + B + "       [+] ENTER USERNAME: " + X
        ).strip()

        if not valid_username(username):
            print(R + "[-] INVALID USERNAME!" + X)
            input("Press ENTER to continue...")
            continue

        generate_links(username, selected)

        input(
            Y + "\n[+] PRESS ENTER TO RETURN TO MAIN MENU..." + X
        )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(R + "\n[!] PROGRAM CLOSED." + X)
        sys.exit(0)
