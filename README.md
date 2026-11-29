<div align="center">

```
  ██████╗██╗   ██╗██████╗ ███████╗██████╗      ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗
 ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗    ██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗
 ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝    ██║  ███╗██║   ██║███████║██████╔╝██║  ██║
 ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗    ██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║
 ╚██████╗   ██║   ██████╔╝███████╗██║  ██║    ╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝
  ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝     ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝
```

# 🛡️ CYBER-GUARD-FXA-999
### Advanced OSINT & Intelligence Gathering Tool

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-green?style=for-the-badge)](https://github.com/termux)
[![Version](https://img.shields.io/badge/Version-1.0-orange?style=for-the-badge)](#)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](#)
[![Purpose](https://img.shields.io/badge/Purpose-Educational%20Only-red?style=for-the-badge)](#)
[![GitHub Stars](https://img.shields.io/github/stars/ashikurfxa-tech/CYBER-GUARD-FXA-999?style=for-the-badge)](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999/stargazers)

**Author :** AshikurFXA
**GitHub :** [ashikurfxa-tech/CYBER-GUARD-FXA-999](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999)

> ⚠️ **For Educational Purpose Only — অনুমতি ছাড়া ব্যবহার করা ILLEGAL**

</div>

---

## ⚠️ Legal Disclaimer / আইনি সতর্কতা

```
এই টুলটি শুধুমাত্র শিক্ষামূলক এবং Cybersecurity শেখার উদ্দেশ্যে তৈরি।
This tool is created ONLY for Educational & Research Purpose.

✗  অন্যের device বা account-এ permission ছাড়া ব্যবহার করা ILLEGAL।
✗  Unauthorized use against any target is a criminal offense.
✓  শুধুমাত্র নিজের system বা CTF/Lab environment-এ ব্যবহার করুন।
✓  Use ONLY on systems you own or have written permission to test.

Developer (AshikurFXA) কোনো misuse-এর জন্য দায়ী নয়।
```

---

## 📌 টুলটি কী? / What is This Tool?

**CYBER-GUARD-FXA-999** হলো একটি Python-based OSINT (Open Source Intelligence) tool।
এটি দিয়ে আপনি publicly available তথ্য ব্যবহার করে —

- Phone number দিয়ে location ও carrier info বের করতে পারবেন
- Gmail ID দিয়ে সংযুক্ত platform গুলো খুঁজে পাবেন
- Username দিয়ে 24+ platform-এ profile search করতে পারবেন
- IP address track করতে পারবেন
- Domain সম্পর্কে সম্পূর্ণ তথ্য বের করতে পারবেন
- সব তথ্য মিলিয়ে একটি complete profile report তৈরি করতে পারবেন

---

## ✨ Features / সুবিধাসমূহ

| নম্বর | Module | কাজ |
|-------|--------|-----|
| `01` | 📱 Phone OSINT | Phone number দিয়ে Location, carrier, line type বের করা |
| `02` | 📧 Gmail OSINT | Gmail ID দিয়ে সব publicly linked info বের করা |
| `03` | 🌐 Platform Checker | Gmail ID যে সব platform-এ registered তা খোঁজা |
| `04` | 👤 Username Search | Username দিয়ে 24+ platform-এ profile hunt |
| `05` | 🔎 IP Tracker | IP address দিয়ে geolocation, ISP, ASN বের করা |
| `06` | 🌍 Domain OSINT | DNS records, HTTP headers, subdomain scan |
| `07` | 📲 Social Profile Hunt | Real name দিয়ে social profile search links |
| `08` | 🛡️ Full Profile Build | সব তথ্য মিলিয়ে একটি complete report তৈরি |
| `09` | ℹ️ About | Tool সম্পর্কে তথ্য |
| `00` | ❌ Exit | Tool বন্ধ করা |

---

## 📱 Termux-এ Install করার সম্পূর্ণ নিয়ম

> এটি Step-by-Step guide। প্রতিটি command একটি একটি করে run করুন।

---

### 🔹 Step 1 — Termux Update করুন

Termux app খুলুন এবং নিচের command দিন:

```bash
pkg update
```

Enter চাপলে কিছু জিজ্ঞেস করলে **Y** চাপুন।

```bash
pkg upgrade -y
```

> এটি করলে Termux-এর সব package latest version-এ update হবে।

---

### 🔹 Step 2 — Python ও Git Install করুন

```bash
pkg install python git -y
```

> **Python** — টুলটি চালানোর জন্য দরকার।
> **Git** — GitHub থেকে টুলটি download করার জন্য দরকার।

Install হতে কিছুটা সময় লাগতে পারে। শেষ হলে পরের step-এ যান।

---

### 🔹 Step 3 — Repository Clone করুন

```bash
git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git
```

> এই command টি GitHub থেকে পুরো টুলটি আপনার Termux-এ download করবে।

---

### 🔹 Step 4 — Tool-এর Folder-এ প্রবেশ করুন

```bash
cd CYBER-GUARD-FXA-999
```

> এখন আপনি tool-এর ভেতরে আছেন।

---

### 🔹 Step 5 — Required Libraries Install করুন

```bash
pip install -r requirements.txt
```

> এটি tool চালানোর জন্য প্রয়োজনীয় সব Python library install করবে।

---

### 🔹 Step 6 — Tool চালু করুন

```bash
python main.py
```

> Tool চালু হবে। প্রথমে একটি Disclaimer দেখাবে — **Enter** চাপুন।

---

### ✅ সব Step একসাথে (Quick Install)

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git
cd CYBER-GUARD-FXA-999
pip install -r requirements.txt
python main.py
```

---

## 💻 Linux / PC-তে Install করার নিয়ম

```bash
# Step 1 — Repository clone করুন
git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git

# Step 2 — Folder-এ প্রবেশ করুন
cd CYBER-GUARD-FXA-999

# Step 3 — Dependencies install করুন
pip3 install -r requirements.txt

# Step 4 — Tool চালু করুন
python3 main.py
```

---

## 🔄 Tool Update করার নিয়ম

পরবর্তীতে নতুন version আসলে update করতে:

```bash
cd CYBER-GUARD-FXA-999
git pull
pip install -r requirements.txt
python main.py
```

---

## 🖥️ Tool কীভাবে ব্যবহার করবেন / How to Use

Tool চালু হলে এরকম একটি Menu দেখাবে:

```
  ╔══════════════════════════════════════════════════════════════════╗
  ║   CYBER-GUARD-FXA-999  —  OSINT Intelligence Suite             ║
  ╠══════════════════════════════════════════════════════════════════╣
  ║
  ║   [ 01 ]  📱  Phone OSINT         →  Location & carrier info
  ║   [ 02 ]  📧  Gmail OSINT         →  Full info lookup by Gmail
  ║   [ 03 ]  🌐  Platform Checker    →  Find platforms by Gmail
  ║   [ 04 ]  👤  Username Search     →  Hunt profiles by username
  ║   [ 05 ]  🔎  IP Tracker          →  Geolocation & ISP by IP
  ║   [ 06 ]  🌍  Domain OSINT        →  DNS, headers, subdomains
  ║   [ 07 ]  📲  Social Profile Hunt →  Find profiles by name
  ║   [ 08 ]  🛡   Full Profile Build  →  Complete report
  ║   [ 09 ]  ℹ   About FXA-999       →  Tool information
  ║   [ 00 ]  ❌  Exit               →  Quit
  ║
  ╚══════════════════════════════════════════════════════════════════╝

  [FXA-999] Choose option:
```

শুধু **number টাইপ করুন** এবং **Enter চাপুন**।

---

### 📱 Module 01 — Phone OSINT ব্যবহার করা

```
[FXA-999] Choose option: 01
```

এরপর:
```
[FXA-999] Enter phone number with country code: +8801XXXXXXXXX
```

> **Country code সহ number দিন।**
> Bangladesh → `+880`
> India → `+91`
> USA → `+1`

Output-এ যা দেখাবে:
```
[+]  Number (Input)         : +8801XXXXXXXXX
[+]  Detected Country       : Bangladesh
[+]  Total Digits           : 13
[+]  Carrier                : Grameenphone / Robi / Banglalink
[+]  Line Type              : Mobile
[+]  Format                 : E.164 (International)
```

Result save করতে চাইলে:
```
[FXA-999] Save result? (y/n): y
```
একটি `.txt` file তৈরি হবে same folder-এ।

---

### 📧 Module 02 — Gmail OSINT ব্যবহার করা

```
[FXA-999] Choose option: 02
```

এরপর:
```
[FXA-999] Enter Gmail address: target@gmail.com
```

Output-এ যা দেখাবে:
```
[+]  Gmail Address          : target@gmail.com
[+]  Username               : target
[+]  Profile URL            : https://profiles.google.com/target
[+]  YouTube                : https://www.youtube.com/@target
[+]  Blogger                : https://target.blogspot.com
[+]  Gravatar               : https://en.gravatar.com/target
[+]  MX Records             : gmail-smtp-in.l.google.com
[+]  Data Breaches          : 2 breach(es) found
```

---

### 🌐 Module 03 — Platform Checker ব্যবহার করা

```
[FXA-999] Choose option: 03
```

এরপর Gmail দিন। Tool স্বয়ংক্রিয়ভাবে 20+ platform check করবে।

Output-এ যা দেখাবে:
```
[FOUND]  GitHub              https://github.com/target
[FOUND]  Gravatar            https://en.gravatar.com/target
[FOUND]  Medium              https://medium.com/@target
[  --  ] Pinterest
[  --  ] Steam
```

> `[FOUND]` মানে ওই platform-এ account পাওয়া গেছে।
> `[  --  ]` মানে পাওয়া যায়নি।

---

### 👤 Module 04 — Username Search ব্যবহার করা

```
[FXA-999] Choose option: 04
```

এরপর:
```
[FXA-999] Enter username to search: ashikurfxa
```

Tool 24+ platform-এ username search করবে এবং পাওয়া সব profile দেখাবে।

---

### 🔎 Module 05 — IP Tracker ব্যবহার করা

```
[FXA-999] Choose option: 05
```

এরপর:
```
[FXA-999] Enter IP address (or press Enter for your own IP): 8.8.8.8
```

> Enter চাপলে আপনার নিজের public IP track হবে।

Output-এ যা দেখাবে:
```
[+]  IP Address             : 8.8.8.8
[+]  City                   : Mountain View
[+]  Region                 : California
[+]  Country                : United States
[+]  ISP / Org              : AS15169 Google LLC
[+]  Timezone               : America/Los_Angeles
[+]  Google Maps            : https://maps.google.com/?q=37.4056,-122.0775
```

---

### 🌍 Module 06 — Domain OSINT ব্যবহার করা

```
[FXA-999] Choose option: 06
```

এরপর:
```
[FXA-999] Enter domain: example.com
```

Tool নিচের কাজগুলো করবে:
- IP resolve করবে
- HTTP headers দেখাবে
- DNS records (A, MX, NS, TXT) বের করবে
- 60+ subdomain check করবে

---

### 📲 Module 07 — Social Profile Hunt ব্যবহার করা

```
[FXA-999] Choose option: 07
```

এরপর:
```
[FXA-999] Enter full name: Ashikur Rahman
```

Tool LinkedIn, Facebook, Twitter, GitHub সহ 14টি platform-এর search link তৈরি করবে।
আপনি link গুলো browser-এ খুলে manually verify করতে পারবেন।

---

### 🛡️ Module 08 — Full Profile Build ব্যবহার করা

```
[FXA-999] Choose option: 08
```

এরপর একে একে জিজ্ঞেস করবে:
```
[FXA-999] Full name        : Ashikur Rahman
[FXA-999] Gmail / Email    : target@gmail.com
[FXA-999] Phone number     : +8801XXXXXXXXX
[FXA-999] Username         : ashikurfxa
[FXA-999] IP address       : (Enter চাপুন skip করতে)
```

সব তথ্য মিলিয়ে একটি complete `.txt` report file তৈরি হবে।

---

## 💾 Result Files কোথায় সেভ হয়?

সব result file tool-এর **same folder**-এ save হয়।

```bash
# Saved file গুলো দেখতে
ls *.txt

# যেকোনো file পড়তে
cat phone_8801XXXXXXXXX_20241201_120000.txt
```

File naming format:
```
phone_[number]_[date]_[time].txt
gmail_[username]_[date]_[time].txt
platforms_[username]_[date]_[time].txt
username_[username]_[date]_[time].txt
ip_[address]_[date]_[time].txt
domain_[domain]_[date]_[time].txt
full_profile_[date]_[time].txt
```

---

## ❓ সমস্যা হলে কী করবেন / Troubleshooting

### সমস্যা 1 — `ModuleNotFoundError`
```bash
pip install -r requirements.txt
```

### সমস্যা 2 — `python: command not found`
```bash
pkg install python -y
```

### সমস্যা 3 — `git: command not found`
```bash
pkg install git -y
```

### সমস্যা 4 — Tool চলছে কিন্তু data আসছে না
```
Internet connection check করুন।
Mobile data বা WiFi চালু আছে কিনা দেখুন।
```

### সমস্যা 5 — Permission denied
```bash
chmod +x main.py
python main.py
```

---

## 📂 File Structure

```
CYBER-GUARD-FXA-999/
├── main.py              # Main tool — all 9 modules
├── requirements.txt     # Python dependencies list
└── README.md            # This documentation file
```

---

## 🔧 Requirements

| Requirement | Detail |
|------------|--------|
| Python | 3.8 or higher |
| OS | Termux / Linux / macOS |
| Internet | Required for live lookups |
| Storage | ~5 MB |
| RAM | ~50 MB |

---

## 📜 License

```
MIT License

Copyright (c) 2024 AshikurFXA

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software to use, copy, modify, merge, publish and distribute it
for EDUCATIONAL purposes only.
```

---

## 🤝 Contribute / অবদান রাখুন

নতুন feature যোগ করতে চাইলে:

1. এই repo Fork করুন
2. নতুন branch তৈরি করুন: `git checkout -b feature/new-module`
3. Changes commit করুন: `git commit -m "Add new module"`
4. Push করুন: `git push origin feature/new-module`
5. Pull Request পাঠান

---

<div align="center">

---

**Made with ❤️ by AshikurFXA for Cybersecurity Learners**

[⭐ Star on GitHub](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999) • [🐛 Report Bug](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999/issues) • [💡 Request Feature](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999/issues)

```
Stay Ethical. Learn More. Build Better.
```

</div>
