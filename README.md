# 🔐 Belajar Hacking Etis — Dari NOL sampai EXPERT

> **⚠️ PERINGATAN:** Semua materi ini HANYA untuk edukasi dan latihan di sistem yang SUDAH DIIZINKAN. Menyerang sistem tanpa izin = **ILEGAL** (UU ITE Pasal 30).

---

## 📚 Daftar Isi

### 🟢 Level 1 — Basic (Pemula)
| # | Topik | File |
|---|-------|------|
| 1 | SQL Injection | `Level_1_Basic/01_sql_injection.md` |
| 2 | Brute Force Attack | `Level_1_Basic/02_brute_force.md` |
| 3 | XSS Reflected | `Level_1_Basic/03_xss_reflected.md` |
| 4 | Command Injection | `Level_1_Basic/04_command_injection.md` |
| 5 | File Upload | `Level_1_Basic/05_file_upload.md` |
| 6 | CSRF | `Level_1_Basic/06_csrf.md` |
| 7 | XSS Stored | `Level_1_Basic/07_xss_stored.md` |
| 8 | File Inclusion (LFI/RFI) | `Level_1_Basic/08_file_inclusion.md` |
| 9 | Phishing | `Level_1_Basic/09_phishing.md` |

### 🟡 Level 2 — Tools (Menengah)
| # | Topik | File |
|---|-------|------|
| 10 | SQLMap Automation | `Level_2_Tools/10_sqlmap.md` |
| 11 | Reverse Shell | `Level_2_Tools/11_reverse_shell.md` |
| 12 | Nmap Deep Dive | `Level_2_Tools/12_nmap.md` |

### 🟠 Level 3 — Advanced (Mahir)
| # | Topik | File |
|---|-------|------|
| 13 | Privilege Escalation | `Level_3_Advanced/13_privesc.md` |
| 14 | Password Cracking | `Level_3_Advanced/14_password_cracking.md` |
| 15 | Network Sniffing | `Level_3_Advanced/15_network_sniffing.md` |
| 16 | Web Vulnerability Scanner | `Level_3_Advanced/16_web_scanner.md` |
| 17 | Metasploit Framework | `Level_3_Advanced/17_metasploit.md` |

### 🔴 Level 4 — Expert
| # | Topik | File |
|---|-------|------|
| 18 | Active Directory | `Level_4_Expert/18_active_directory.md` |
| 19 | Cloud Security | `Level_4_Expert/19_cloud_security.md` |
| 20 | Mobile App Hacking | `Level_4_Expert/20_mobile_app.md` |
| 21 | IoT Hacking | `Level_4_Expert/21_iot_hacking.md` |
| 22 | Red Team Operations | `Level_4_Expert/22_red_team.md` |

### ⚫ Level 5 — Master
| # | Topik | File |
|---|-------|------|
| 23 | Bug Bounty Hunting | `Level_5_Master/23_bug_bounty.md` |
| 24 | OSINT Advanced | `Level_5_Master/24_osint.md` |
| 25 | Malware Analysis | `Level_5_Master/25_malware.md` |
| 26 | Reverse Engineering | `Level_5_Master/26_reverse_engineering.md` |
| 27 | Cryptography | `Level_5_Master/27_cryptography.md` |

### 💀 Level 6 — Expert Ultimate
| # | Topik | File |
|---|-------|------|
| 28 | Wireless Hacking | `Level_6_Expert/28_wireless.md` |
| 29 | Social Engineering Advanced | `Level_6_Expert/29_social_engineering.md` |
| 30 | Digital Forensics | `Level_6_Expert/30_forensics.md` |
| 31 | Web3 & Blockchain Security | `Level_6_Expert/31_web3.md` |
| 32 | AI/ML Security | `Level_6_Expert/32_ai_security.md` |

---

## 🛠️ Setup Lab (DVWA)

```bash
# Install Docker
sudo apt-get update && sudo apt-get install -y docker.io

# Jalankan DVWA
docker run -d --name dvwa -p 8080:80 vulnerables/web-dvwa

# Buka browser: http://localhost:8080
# Login: admin / password
# Klik "Create / Reset Database"
```

## 🐍 Python Scripts

Semua script ada di folder `scripts/`:
- `dvwa_session.py` — Helper class untuk DVWA
- `bruteforce_dvwa.py` — Brute force automation
- `sqli_dvwa.py` — SQL Injection automation

## 📋 Cheatsheets

Ringkasan cepat di `cheatsheets/`:
- `payloads.md` — Semua payload penting
- `tools.md` — Daftar tools & command
- `defense.md` — Cara mencegah setiap serangan

---

## ⚡ Prinsip Dasar Keamanan

1. **Prinsip Least Privilege** — Berikan akses seminimal mungkin
2. **Defense in Depth** — Banyak lapisan pertahanan
3. **Input Validation** — JANGAN percaya input user
4. **Security by Design** — Keamanan dari awal, bukan tambahan
5. **Patch & Update** — Selalu update software
6. **Logging & Monitoring** — Catat semua aktivitas
7. **Encrypt Everything** — Data at rest + data in transit
8. **2FA/MFA** — Selalu aktifkan autentikasi dua faktor
9. **Backup** — Backup reguler, test restore
10. **Security Awareness** — Manusia = weakest link

---

> *"The only truly secure system is one that is powered off, cast in a block of concrete."* — Gene Spafford

**License:** MIT — Bebas dipakai untuk edukasi 🎓
