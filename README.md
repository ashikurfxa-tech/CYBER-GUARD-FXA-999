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

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-brightgreen?style=for-the-badge&logo=linux&logoColor=white)](https://github.com/termux)
[![Version](https://img.shields.io/badge/Version-1.0-orange?style=for-the-badge)](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999)
[![Purpose](https://img.shields.io/badge/Purpose-Educational%20Only-red?style=for-the-badge)](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999)
[![Stars](https://img.shields.io/github/stars/ashikurfxa-tech/CYBER-GUARD-FXA-999?style=for-the-badge&color=yellow)](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999/stargazers)

**⚡ FXA-999 | OSINT Intelligence Suite | v1.0 | By 𝐑𝐀𝐊𝐈𝐁-𝐅𝐗𝐀 𝐁𝐃 ⚡**

> ⚠️ **For Educational Purpose Only — অনুমতি ছাড়া ব্যবহার করা ILLEGAL**

</div>

---

## ⚠️ Legal Disclaimer

```
এই টুলটি শুধুমাত্র শিক্ষামূলক উদ্দেশ্যে তৈরি।
This tool is ONLY for Educational & Research Purpose.

✗  অন্যের device বা account-এ permission ছাড়া ব্যবহার করা ILLEGAL।
✗  Unauthorized use against any target is a criminal offense.
✓  শুধুমাত্র নিজের system বা CTF/Lab environment-এ ব্যবহার করুন।

Developer (AshikurFXA) কোনো misuse-এর জন্য দায়ী নয়।
```

---

## 📌 টুলটি কী করে?

**CYBER-GUARD-FXA-999** একটি Python-based OSINT tool।
Publicly available তথ্য collect করার জন্য তৈরি।

| নম্বর | Module | কাজ |
|-------|--------|-----|
| `01` | 📱 Phone OSINT | Phone number দিয়ে Location ও carrier বের করা |
| `02` | 📧 Gmail OSINT | Gmail ID দিয়ে সব linked info বের করা |
| `03` | 🌐 Platform Checker | Gmail ID কোন কোন platform-এ registered |
| `04` | 👤 Username Search | Username দিয়ে 24+ platform-এ profile খোঁজা |
| `05` | 🔎 IP Tracker | IP address দিয়ে location ও ISP বের করা |
| `06` | 🌍 Domain OSINT | DNS, headers, subdomain scan |
| `07` | 📲 Social Profile Hunt | Real name দিয়ে social profile খোঁজা |
| `08` | 🛡️ Full Profile Build | সব তথ্য মিলিয়ে একটি complete report |
| `09` | ℹ️ About | Tool সম্পর্কে তথ্য |
| `00` | ❌ Exit | Tool বন্ধ করা |

---

## 📱 Termux-এ Install করার নিয়ম

> প্রতিটি command আলাদা আলাদাভাবে দিন এবং Enter চাপুন।

---

### 🔹 Step 1 — Termux Update করুন

```bash
pkg update -y
```

```bash
pkg upgrade -y
```

---

### 🔹 Step 2 — Python ও Git Install করুন

```bash
pkg install python git -y
```

---

### 🔹 Step 3 — Tool Download করুন

```bash
git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git
```

---

### 🔹 Step 4 — Folder-এ ঢুকুন

```bash
cd CYBER-GUARD-FXA-999
```

---

### 🔹 Step 5 — Files দেখুন

```bash
ls
```

> এখানে দেখাবে:
> ```
> main.py   requirements.txt   README.md
> ```

---

### 🔹 Step 6 — Libraries Install করুন

```bash
pip install -r requirements.txt
```

---

### 🔹 Step 7 — Tool চালু করুন 🚀

```bash
python main.py
```

---

## 🖥️ Tool কীভাবে Use করবেন

Tool চালু হলে Menu দেখাবে।
**শুধু number টাইপ করুন এবং Enter চাপুন।**

```
  ╔══════════════════════════════════════════════════╗
  ║   CYBER-GUARD-FXA-999  —  OSINT Suite           ║
  ╠══════════════════════════════════════════════════╣
  ║  [ 01 ]  Phone OSINT      → Location by number  ║
  ║  [ 02 ]  Gmail OSINT      → Info by Gmail ID    ║
  ║  [ 03 ]  Platform Checker → Find linked sites   ║
  ║  [ 04 ]  Username Search  → Hunt 24+ platforms  ║
  ║  [ 05 ]  IP Tracker       → Location by IP      ║
  ║  [ 06 ]  Domain OSINT     → DNS & subdomains    ║
  ║  [ 07 ]  Social Hunt      → Find by real name   ║
  ║  [ 08 ]  Full Profile     → Complete report     ║
  ║  [ 09 ]  About            → Tool info           ║
  ║  [ 00 ]  Exit             → Quit                ║
  ╚══════════════════════════════════════════════════╝

  [FXA-999] Choose option:
```

---

## 💾 Result Save করা

যেকোনো module-এ result আসার পর:
```
[FXA-999] Save result? (y/n): y
```
> **y** চাপলে `.txt` file তৈরি হবে।

Saved files দেখতে:
```bash
ls *.txt
```

---

## 🔄 পরের বার Tool চালাতে

```bash
cd CYBER-GUARD-FXA-999
python main.py
```

---

## 🔄 Tool Update করতে

```bash
cd CYBER-GUARD-FXA-999
git pull
python main.py
```

---

## ⚡ One-Click Install

> এই পুরো line টা copy করে Termux-এ paste করুন।
> সব কিছু automatically হবে এবং Tool সরাসরি চালু হয়ে যাবে।

```bash
pkg update -y && pkg upgrade -y && pkg install python git -y && git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git && cd CYBER-GUARD-FXA-999 && pip install -r requirements.txt && python main.py
```

---

## ❓ সমস্যা হলে

| সমস্যা | সমাধান |
|--------|--------|
| `python: command not found` | `pkg install python -y` |
| `git: command not found` | `pkg install git -y` |
| `ModuleNotFoundError` | `pip install -r requirements.txt` |
| `No such file or directory` | `cd ~ && cd CYBER-GUARD-FXA-999` |
| Internet নেই | Mobile data বা WiFi চালু করুন |
| আবার install করতে | `cd ~ && rm -rf CYBER-GUARD-FXA-999` তারপর One-Click Install |

---

## 📂 File Structure

```
CYBER-GUARD-FXA-999/
├── main.py              ← মূল tool
├── requirements.txt     ← Library list
└── README.md            ← Documentation
```

---

## 📜 License

```
MIT License — Free for Educational Use
Copyright (c) 2024 AshikurFXA
```

---

<div align="center">

---

**Made with ❤️ by AshikurFXA**

[⭐ Star on GitHub](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999) • [🐛 Report Bug](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999/issues) • [💡 Request Feature](https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999/issues)

```
Stay Ethical. Learn More. Build Better.
```

</div>
