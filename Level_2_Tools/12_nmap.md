# 🔍 Nmap Deep Dive

## Apa itu?
Network mapper — scanner port, detect service, identify OS di target.

## Perintah Dasar

```bash
# Quick scan — top 1000 port
nmap TARGET

# Scan semua port
nmap -p- TARGET

# Service version detection
nmap -sV TARGET

# OS detection
nmap -O TARGET

# Aggressive scan (semua info)
nmap -A TARGET

# Scan tanpa di-detect (stealth)
nmap -sS TARGET

# NSE scripts
nmap --script=http-title,http-headers TARGET

# Vuln scan
nmap --script=vuln TARGET

# Output ke file
nmap -oA result TARGET
```

## Port Penting

| Port | Service | Risk |
|------|---------|------|
| 22 | SSH | Brute force |
| 80 | HTTP | Web vuln |
| 443 | HTTPS | Web vuln |
| 3306 | MySQL | SQLi |
| 3389 | RDP | Brute force |
| 8080 | HTTP Proxy | Web vuln |

## Pertahanan
- ✅ Firewall — tutup port gak dipakai
- ✅ IDS/IPS — monitor scan attempts
- ✅ Fail2ban — blokir IP scanning
