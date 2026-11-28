
# CYBERFXA

### USER OSINT TRACKER

A Python-based Termux tool for checking publicly accessible profile URLs across multiple social media and developer platforms.

![Python](https://img.shields.io/badge/Python-3-blue)
![Platform](https://img.shields.io/badge/Platform-Termux-green)
![Version](https://img.shields.io/badge/Version-1.0.0-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## FEATURES

- Multi-platform public profile checks
- Username-based search
- Concurrent HTTP requests
- Simple terminal interface
- Termux support
- Lightweight Python implementation
- No external Python dependencies

## SUPPORTED PLATFORMS

| Platform | Supported |
|---|---|
| GitHub | YES |
| Instagram | YES |
| TikTok | YES |
| Reddit | YES |
| Pinterest | YES |
| Medium | YES |
| Twitch | YES |
| SoundCloud | YES |
| GitLab | YES |
| Codeberg | YES |

Platform responses may vary. A FOUND result only indicates
that a profile URL returned HTTP 200; it does not verify
the account owner's identity.

## INSTALLATION

### 1. Update Termux

```bash
pkg update && pkg upgrade -y
```

### 2. Install Git and Python

```bash
pkg install git python -y
```

### 3. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Cyberfxa.git
```

### 4. Enter Directory

```bash
cd Cyberfxa
```

### 5. Run Installer

```bash
chmod +x install.sh
bash install.sh
```

### 6. Reload Terminal Configuration

```bash
source ~/.bashrc
```

## USAGE

Interactive mode:

```bash
cyberfxa
```

Search a username:

```bash
cyberfxa -u username
```

Help:

```bash
cyberfxa --help
```

Version:

```bash
cyberfxa --version
```

## OUTPUT

```text
CYBERFXA USER OSINT TRACKER

[+] Target Username: example

PLATFORM        STATUS
--------------------------------
GitHub          FOUND
Instagram       UNKNOWN
TikTok          NOT FOUND
Reddit          FOUND
--------------------------------
```

## DISCLAIMER

Cyberfxa is intended for educational purposes and
privacy-respecting research of publicly accessible
profile URLs.

- Do not use this tool to harass or target individuals.
- Do not attempt unauthorized account access.
- Do not bypass authentication or platform protections.
- Respect platform terms and applicable privacy laws.
- Results are not proof of identity or account ownership.

## LICENSE

MIT License.

Copyright (c) 2026 Cyberfxa
