# 🔐 Brute Force Attack

## Apa itu?
Mencoba SEMUA kemungkinan password sampai ketemu yang benar.

## Analogi
Brankas punya PIN 4 digit. Kamu coba: 0000, 0001, 0002... sampai brankas terbuka!

## Jenis Brute Force

| Jenis | Cara | Contoh |
|-------|------|--------|
| **Dictionary** | Coba dari daftar password | password123, admin, qwerty |
| **Brute Force Murni** | Semua kombinasi | a, b, c... aa, ab... |
| **Hybrid** | Dictionary + angka/simbol | password1, password123 |
| **Credential Stuffing** | Pakai data breach | Password dari LinkedIn leak |

## Praktek di DVWA

### Step 1: Login DVWA
### Step 2: Buka Brute Force menu
### Step 3: Coba login manual
- Username: `admin`
- Password: coba `123456` → ❌ Gagal
- Password: coba `password` → ✅ Berhasil!

### Step 4: Script Otomatis
```python
import requests

passwords = ["123456", "password", "admin", "qwerty", "letmein"]
for pwd in passwords:
    r = requests.get("http://localhost:8080/vulnerabilities/brute/",
                     params={"username": "admin", "password": pwd, "Login": "Login"},
                     cookies={"PHPSESSID": "your_session"})
    if "incorrect" not in r.text.lower():
        print(f"FOUND: admin:{pwd}")
        break
```

## Tools
- **Hydra** — brute force HTTP/SSH/FTP (50+ protokol)
- **John the Ripper** — crack hash offline
- **Hashcat** — GPU-powered hash cracker
- **Burp Suite Intruder** — GUI brute force
- **Medusa** — multi-threaded brute force

## Pertahanan
- ✅ **CAPTCHA** — cegah bot
- ✅ **Rate Limiting** — max 5 percobaan/menit
- ✅ **Account Lockout** — lock setelah 5x gagal
- ✅ **2FA** — walau password ketahuan masih aman
- ✅ **Password kuat** — min 12 karakter
- ✅ **Fail2ban** — blokir IP mencurigakan
