# 🎯 Bug Bounty Hunting

## Apa itu?
Program reward dari perusahaan — temukan bug, dapat UANG!

| Bug | Reward Range |
|-----|-------------|
| SQL Injection | $1,000 - $50,000 |
| Stored XSS | $500 - $20,000 |
| Command Injection | $5,000 - $100,000 |
| RCE | $5,000 - $500,000 |
| SSRF | $1,000 - $25,000 |

## Platform
- **HackerOne** — hackerone.com
- **Bugcrowd** — bugcrowd.com
- **Immunefi** — immunefi.com (Web3 focus)

## Workflow

### 1. Reconnaissance
```bash
# Subdomain enum
subfinder -d target.com -o subdomains.txt

# Port scan
nmap -sV -p- -oA target target.com

# Web tech
httpx -l subdomains.txt -tech-detect

# Directory brute force
ffuf -u https://target.com/FUZZ -w common.txt
```

### 2. Testing
1. SQLi, XSS, CSRF
2. Authentication/Authorization bypass
3. IDOR (Insecure Direct Object Reference)
4. SSRF (Server-Side Request Forgery)
5. File upload

### 3. Report Writing
```
Title: [SQLi] in /api/users endpoint
Severity: Critical (CVSS 9.8)
Summary: Unparameterized query allows...
Steps to Reproduce: 1, 2, 3...
Impact: Attacker can extract all user data
Fix: Use prepared statements
```

## Pertahanan
- ✅ Responsible disclosure program
- ✅ Regular security audits
- ✅ Bug bounty platform
