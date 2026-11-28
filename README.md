<p align="center">
  <img src="assets/cyberfxa-banner.png" width="100%" alt="CYBERFXA Banner">
</p><h1 align="center">CYBERFXA</h1><h3 align="center">USER OSINT TRACKER</h3><p align="center">
  <b>Public Username Profile Discovery Tool for Termux</b>
</p><p align="center">
  <img src="https://img.shields.io/badge/Python-3-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Platform-Termux-green?style=for-the-badge" alt="Termux">
  <img src="https://img.shields.io/badge/Version-1.0.0-orange?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License">
</p><p align="center">
  A lightweight command-line tool for checking publicly accessible username profile URLs across multiple platforms.
</p>---

TABLE OF CONTENTS

- "About" (#-about-cyberfxa)
- "Features" (#-features)
- "Supported Platforms" (#-supported-platforms)
- "Requirements" (#-requirements)
- "Installation" (#-installation)
- "Usage" (#-usage)
- "Example Output" (#-example-output)
- "Project Structure" (#-project-structure)
- "Disclaimer" (#-disclaimer)
- "License" (#-license)

---

ABOUT CYBERFXA

CYBERFXA is a Python-based public profile discovery utility developed for Termux.

It checks username-based profile URLs on selected social media, community, and developer platforms.

The tool is designed with a simple terminal interface and lightweight implementation.

FEATURES

Feature| Description
Username Search| Search public profile URLs
Multi-Platform| Check multiple platforms
Concurrent Requests| Perform limited parallel checks
Terminal Interface| Simple command-line experience
Termux Support| Designed for Android Termux
Lightweight| Uses Python standard library
No Extra Dependencies| No third-party Python packages required

SUPPORTED PLATFORMS

No.| Platform
01| GitHub
02| Instagram
03| TikTok
04| Reddit
05| Pinterest
06| Medium
07| Twitch
08| SoundCloud
09| GitLab
10| Codeberg

Important: Platform responses vary. A FOUND result only indicates that the profile URL returned HTTP 200. It does not verify account ownership or identity.

REQUIREMENTS

- Android device
- Termux
- Internet connection
- Python 3
- Git

INSTALLATION

Follow the steps in order.

STEP 01 — Update Termux

pkg update && pkg upgrade -y

STEP 02 — Install Git and Python

pkg install git python -y

STEP 03 — Clone CYBERFXA

git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git

STEP 04 — Open Project Directory

cd CYBER-GUARD-FXA-999

STEP 05 — Run Installer

chmod +x install.sh
bash install.sh

STEP 06 — Start CYBERFXA

cyberfxa

Installation completed!

USAGE

1. Interactive Mode

cyberfxa

2. Search a Username

cyberfxa -u username

Replace "username" with the username you want to check.

3. Show Help

cyberfxa --help

4. Show Version

cyberfxa --version

EXAMPLE OUTPUT

CYBERFXA USER OSINT TRACKER

[+] Target Username: example
[+] Searching public profile URLs...

PLATFORM        STATUS
--------------------------------
GitHub          FOUND
Instagram       UNKNOWN
TikTok          NOT FOUND
Reddit          FOUND
--------------------------------

[+] Profiles responding: 2

Status meanings:

- FOUND: HTTP 200 response.
- NOT FOUND: HTTP 404 response.
- UNKNOWN: The platform did not provide a reliable response.

PROJECT STRUCTURE

CYBER-GUARD-FXA-999/
│
├── assets/
│   └── cyberfxa-banner.png
│
├── cyberfxa.py
├── install.sh
├── requirements.txt
├── LICENSE
├── .gitignore
└── README.md

PRIVACY & RESPONSIBLE USE

CYBERFXA is intended for educational purposes and privacy-respecting research of publicly accessible profile URLs.

- Only use it for legitimate research.
- Respect individual privacy.
- Do not use it to harass or target individuals.
- Do not attempt unauthorized account access.
- Do not bypass authentication or platform protections.
- Follow applicable laws and platform terms.

DISCLAIMER

The developer does not guarantee the accuracy or availability of results.

A matching username does not establish that two accounts belong to the same person.

Users are responsible for ensuring their use complies with applicable laws and platform policies.

LICENSE

This project is distributed under the MIT License.

Copyright (c) 2026 Cyberfxa

---

<p align="center">
  <b>CYBERFXA — PUBLIC PROFILE DISCOVERY</b>
  <br>
  Built for Termux
</p>
