
#!/usr/bin/env python3

import re
import sys
import shutil
from urllib.parse import quote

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
    print("\033[2J\033[H", end="")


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
    print(W + "           PUBLIC PROFILE LINK GENERATOR" + X)
    print(C + "                 DEVELOPER: RAKIB" + X)


def menu():
    width = 88

    print(C + B + "\n╔" + "═" * width + "╗" + X)
    heading = "CYBERFXA MAIN MENU"
    print(C + "║" + X + heading.center(width) + C + "║" + X)
    print(C + B + "╠" + "═" * width + "╣" + X)

    for i in range(10):
        a = f"[{i+1:02d}] {PLATFORMS[i][0]}"
        b = f"[{i+11:02d}] {PLATFORMS[i+10][0]}"
        c = f"[{i+21:02d}] {PLATFORMS[i+20][0]}"

        line = f"  {a:<25} {b:<25} {c:<25}"
        print(C + "║" + X + line.ljust(width) + C + "║" + X)

    print(C + B + "╠" + "═" * width + "╣" + X)

    bottom = "  [00] ALL PLATFORMS"
    right = "[99] EXIT"
    print(C + "║" + X + bottom.ljust(width-len(right)) +
          right + C + "║" + X)

    print(C + B + "╚" + "═" * width + "╝" + X)


def valid_username(name):
    return bool(re.fullmatch(r"[A-Za-z0-9_.-]{1,50}", name))


def generate_links(username, selected):
    encoded = quote(username, safe="._-")

    print()
    print(G + B + "========== PROFILE URL RESULTS ==========" + X)
    print(Y + "Username: " + W + username + X)
    print()

    for name, template in selected:
        url = template.format(encoded)
        print(G + "[+] " + name + X)
        print(C + url + X)
        print()

    print(Y + "[!] These are generated URL candidates." + X)
    print(Y + "[!] They do not confirm that an account exists." + X)
    print(Y + "[!] Check only public profiles you are authorized to view." + X)


def main():
    while True:
        clear()
        banner()
        menu()

        print()
        choice = input(
            G + "          [+] ENTER OPTION: " + X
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
            input("Press ENTER...")
            continue

        print()
        username = input(
            G + "          [+] ENTER USERNAME: " + X
        ).strip()

        if not valid_username(username):
            print(R + "[-] Invalid username format!" + X)
            input("Press ENTER...")
            continue

        generate_links(username, selected)

        print()
        input(Y + "[+] Press ENTER to return to MAIN MENU..." + X)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(R + "\n[!] EXITED" + X)
        sys.exit(0)
