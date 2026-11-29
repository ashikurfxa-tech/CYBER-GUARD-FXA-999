<div align="center">

```
  ██████╗██╗   ██╗██████╗ ███████╗██████╗ ███████╗ ██████╗ █████╗ ███╗   ██╗
 ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗██╔════╝██╔════╝██╔══██╗████╗  ██║
 ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝███████╗██║     ███████║██╔██╗ ██║
 ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗╚════██║██║     ██╔══██║██║╚██╗██║
 ╚██████╗   ██║   ██████╔╝███████╗██║  ██║███████║╚██████╗██║  ██║██║ ╚████║
  ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
```

# 🛡️ CyberScan
### Ethical Hacking & Recon Tool

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Platform](https://img.shields.io/badge/Platform-Termux%20|%20Linux-green?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)
![Purpose](https://img.shields.io/badge/Purpose-Educational%20Only-red?style=for-the-badge)

> ⚠️ **শুধুমাত্র শিক্ষামূলক উদ্দেশ্যে | Only for Educational Purpose**

</div>

---

## 📌 বিবরণ | Description

**CyberScan** একটি Python-ভিত্তিক ethical hacking ও network reconnaissance টুল। এটি cybersecurity শিক্ষার্থীদের জন্য তৈরি করা হয়েছে, যারা network analysis, port scanning এবং OSINT সম্পর্কে শিখতে চায়।

---

## ✨ ফিচারসমূহ | Features

| মডিউল | কাজ |
|-------|-----|
| 🔍 **Port Scanner** | Multi-threaded port scan — common/custom/full range |
| 🌍 **IP Information** | Geolocation, ISP, ASN, timezone, coordinates |
| 🌐 **Subdomain Finder** | Built-in wordlist দিয়ে subdomain enumeration |
| 🏷️ **Banner Grabbing** | Service version ও banner তথ্য |
| 🔎 **DNS Lookup** | A, AAAA, MX, NS, TXT, CNAME, SOA records |
| 📡 **Ping Sweep** | Local network-এ live host detection |

---

## 📱 Termux-এ Install করার নিয়ম

### Step 1 — Termux Setup
```bash
pkg update && pkg upgrade -y
pkg install python git -y
```

### Step 2 — Repository Clone করো
```bash
git clone https://github.com/YOUR_USERNAME/CyberScan.git
cd CyberScan
```

### Step 3 — Dependencies Install করো
```bash
pip install -r requirements.txt
```

### Step 4 — Tool চালাও
```bash
python main.py
```

---

## 💻 Linux/PC-তে Install করার নিয়ম

```bash
git clone https://github.com/YOUR_USERNAME/CyberScan.git
cd CyberScan
pip3 install -r requirements.txt
python3 main.py
```

---

## 🖥️ Screenshot

```
  [1] Port Scanner      : Target-এর open port খুঁজে বের করো
  [2] IP Information    : IP বা Domain সম্পর্কে তথ্য বের করো
  [3] Subdomain Finder  : Target-এর subdomain খোঁজো
  [4] Banner Grabbing   : Port-এর service banner দেখো
  [5] DNS Lookup        : DNS records বের করো
  [6] Ping Sweep        : Network range-এ live hosts খোঁজো
  [0] Exit              : বের হও
```

---

## 📂 File Structure

```
CyberScan/
├── main.py              # মূল কোড
├── requirements.txt     # Dependencies
└── README.md            # Documentation
```

---

## ⚙️ Requirements

- Python `3.8+`
- Termux / Linux / macOS
- Internet connection (IP Info ও DNS Lookup-এর জন্য)

---

## ⚠️ Legal Disclaimer

```
This tool is created ONLY for educational and
cybersecurity learning purposes.

✗ অন্যের server বা network-এ permission ছাড়া scan করা ILLEGAL।
✗ Unauthorized use is a criminal offense.
✓ শুধুমাত্র নিজের system বা CTF/Lab-এ ব্যবহার করো।

Developer is NOT responsible for any misuse.
```

---

## 📜 License

MIT License — Free to use for educational purposes.

---

<div align="center">

Made with ❤️ for Cybersecurity Learners

**⭐ GitHub-এ Star দিতে ভুলো না!**

</div>
