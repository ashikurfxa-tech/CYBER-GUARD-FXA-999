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
এটি দিয়ে publicly available তথ্য collect করা যায়।

| নম্বর | Module | কাজ |
|-------|--------|-----|
| `01` | 📱 Phone OSINT | Phone number দিয়ে Location, carrier বের করা |
| `02` | 📧 Gmail OSINT | Gmail ID দিয়ে সব linked info বের করা |
| `03` | 🌐 Platform Checker | Gmail ID কোন কোন platform-এ আছে |
| `04` | 👤 Username Search | Username দিয়ে 24+ platform-এ profile খোঁজা |
| `05` | 🔎 IP Tracker | IP address দিয়ে location ও ISP বের করা |
| `06` | 🌍 Domain OSINT | DNS, headers, subdomain scan |
| `07` | 📲 Social Profile Hunt | Real name দিয়ে social profile খোঁজা |
| `08` | 🛡️ Full Profile Build | সব তথ্য মিলিয়ে একটি complete report |
| `09` | ℹ️ About | Tool সম্পর্কে তথ্য |
| `00` | ❌ Exit | Tool বন্ধ করা |

---

## 📱 Termux-এ Install করার নিয়ম (Step by Step)

> প্রতিটি command আলাদা আলাদাভাবে দিন এবং Enter চাপুন।
> একটি command শেষ হলে তারপর পরের command দিন।

---

### 🔹 Step 1 — Termux Update করুন

```bash
pkg update -y
```
> ⏳ এটি শেষ হতে কিছুটা সময় লাগবে। শেষ হলে পরের command দিন।

```bash
pkg upgrade -y
```
> ⏳ কিছু জিজ্ঞেস করলে **Y** চাপুন এবং Enter দিন।

---

### 🔹 Step 2 — Python ও Git Install করুন

```bash
pkg install python git -y
```
> ⏳ Install হতে সময় লাগবে। শেষ হওয়ার পর পরের command দিন।

---

### 🔹 Step 3 — Tool Download করুন (Clone)

```bash
git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git
```
> ✅ এটি GitHub থেকে পুরো tool আপনার phone-এ download করবে।

---

### 🔹 Step 4 — Tool-এর Folder-এ ঢুকুন

```bash
cd CYBER-GUARD-FXA-999
```
> ✅ এই command দেওয়ার পর আপনি tool-এর ভেতরে প্রবেশ করবেন।

---

### 🔹 Step 5 — Files ঠিকমতো আছে কিনা দেখুন

```bash
ls
```

> ✅ এই command দেওয়ার পর নিচের ৩টি file দেখাবে:
> ```
> main.py
> requirements.txt
> README.md
> ```
> যদি এই files না দেখায় তাহলে Step 3 আবার করুন।

---

### 🔹 Step 6 — Required Libraries Install করুন

```bash
pip install -r requirements.txt
```
> ✅ Tool চালানোর জন্য দরকারি সব library install হবে।

---

### 🔹 Step 7 — Tool চালু করুন 🚀

```bash
python main.py
```
> ✅ এই command দিলেই **CYBER-GUARD-FXA-999** চালু হয়ে যাবে!

---

## 🚀 Tool চালু হলে কীভাবে Use করবেন

Tool চালু হলে এরকম Menu দেখাবে:

```
  [ 01 ]  📱  Phone OSINT
  [ 02 ]  📧  Gmail OSINT
  [ 03 ]  🌐  Platform Checker
  [ 04 ]  👤  Username Search
  [ 05 ]  🔎  IP Tracker
  [ 06 ]  🌍  Domain OSINT
  [ 07 ]  📲  Social Profile Hunt
  [ 08 ]  🛡   Full Profile Build
  [ 09 ]  ℹ   About FXA-999
  [ 00 ]  ❌  Exit

  [FXA-999] Choose option:
```

**👉 শুধু Number টাইপ করুন এবং Enter চাপুন।**

---

### 📱 Phone OSINT ব্যবহার করা

```
[FXA-999] Choose option: 01
```
তারপর:
```
[FXA-999] Enter phone number with country code: +8801XXXXXXXXX
```

> Country code সহ number দিতে হবে।
> Bangladesh → `+880`
> India → `+91`
> USA → `+1`

---

### 📧 Gmail OSINT ব্যবহার করা

```
[FXA-999] Choose option: 02
```
তারপর:
```
[FXA-999] Enter Gmail address: target@gmail.com
```

---

### 🌐 Platform Checker ব্যবহার করা

```
[FXA-999] Choose option: 03
```
তারপর:
```
[FXA-999] Enter Gmail address: target@gmail.com
```
> Tool স্বয়ংক্রিয়ভাবে 20+ platform check করবে।
> `[FOUND]` মানে ওই platform-এ account আছে।
> `[ -- ]` মানে নেই।

---

### 👤 Username Search ব্যবহার করা

```
[FXA-999] Choose option: 04
```
তারপর:
```
[FXA-999] Enter username to search: ashikurfxa
```
> 24+ platform-এ username search হবে।

---

### 🔎 IP Tracker ব্যবহার করা

```
[FXA-999] Choose option: 05
```
তারপর:
```
[FXA-999] Enter IP address: 8.8.8.8
```
> Enter চাপলে নিজের IP track হবে।

---

### 💾 Result Save করা

যেকোনো module-এ result আসার পর জিজ্ঞেস করবে:
```
[FXA-999] Save result? (y/n):
```
> **y** চাপলে একটি `.txt` file তৈরি হবে।
> File টি tool-এর same folder-এ save হবে।

Saved files দেখতে:
```bash
ls *.txt
```

File পড়তে:
```bash
cat filename.txt
```

---

### ❌ Tool বন্ধ করা

```
[FXA-999] Choose option: 00
```

---

## ⚡ পরের বার Tool চালাতে

প্রতিবার নতুন করে install করতে হবে না।
পরের বার শুধু এই commands দিন:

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

## ⚡ সব Commands একসাথে (One-Click Install)

> এই পুরো block টা copy করুন, Termux-এ paste করুন, Enter চাপুন।
> সব কিছু automatically হবে এবং সরাসরি Tool চালু হয়ে যাবে।

```bash
pkg update -y && pkg upgrade -y && pkg install python git -y && git clone https://github.com/ashikurfxa-tech/CYBER-GUARD-FXA-999.git && cd CYBER-GUARD-FXA-999 && pip install -r requirements.txt && python main.py
```

> ✅ এই একটি command দিলেই —
> - Termux update হবে
> - Python ও Git install হবে
> - Tool download হবে
> - Libraries install হবে
> - Tool সরাসরি চালু হয়ে যাবে

---

## ❓ সমস্যা হলে

| সমস্যা | সমাধান |
|--------|--------|
| `python: command not found` | `pkg install python -y` |
| `git: command not found` | `pkg install git -y` |
| `ModuleNotFoundError` | `pip install -r requirements.txt` |
| `No such file or directory` | `cd ~ && cd CYBER-GUARD-FXA-999` |
| Internet নেই | Mobile data বা WiFi চালু করুন |
| Tool আবার install করতে | `cd ~ && rm -rf CYBER-GUARD-FXA-999` তারপর One-Click Install দিন |

---

## 📂 File Structure

```
CYBER-GUARD-FXA-999/
├── main.py              ← মূল tool (সব module এখানে)
├── requirements.txt     ← Library list
└── README.md            ← এই documentation
```

---

## 🔧 System Requirements

| বিষয় | দরকার |
|------|-------|
| Python | 3.8 বা তার বেশি |
| OS | Termux / Linux / macOS |
| Internet | Live lookup-এর জন্য দরকার |
| Storage | মাত্র ~5 MB |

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
