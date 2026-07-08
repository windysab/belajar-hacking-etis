# 🔎 Web Vulnerability Scanner

## Apa itu?
Tool otomatis untuk scan website mencari celah keamanan.

## Analogi
Satpam keliling gedung, cek semua pintu & jendela — ada yang terkunci? ada yang rusak?

## Tools

### Nikto
```bash
nikto -h http://localhost:8080
```

### Dirb / Gobuster (Directory Brute Force)
```bash
# Cari hidden directory
gobuster dir -u http://localhost:8080 -w /usr/share/wordlists/dirb/common.txt
```

### Nuclei (Template-based)
```bash
nuclei -u http://localhost:8080 -t cves/
```

### OWASP ZAP
- GUI-based
- Active & passive scan
- Spider website otomatis

## Yang di-scan
- Hidden directories & files
- Missing security headers
- Known CVE
- SQLi, XSS, Command Injection
- Default credentials
- Information disclosure

## Pertahanan
- ✅ Regular vulnerability scanning
- ✅ Patch management
- ✅ Security headers (CSP, HSTS, X-Frame-Options)
