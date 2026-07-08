# 🛡️ Cheat Sheet — Pertahanan

## OWASP Top 10 Defense

| Vuln | Pertahanan |
|------|-----------|
| **SQL Injection** | Prepared Statements, Input Validation |
| **XSS** | Output Encoding, CSP, HttpOnly Cookies |
| **CSRF** | CSRF Tokens, SameSite Cookies |
| **Broken Auth** | MFA, Rate Limiting, Strong Passwords |
| **File Upload** | Whitelist extensions, Scan, Rename |
| **Command Injection** | Input Validation, Avoid shell exec |
| **XXE** | Disable external entities |
| **Broken Access Control** | RBAC, Deny by default |
| **Security Misconfiguration** | Hardening, Remove defaults |
| **Sensitive Data Exposure** | Encryption, Minimize data |

## General Security Principles

1. **Defense in Depth** — Multiple layers
2. **Least Privilege** — Minimal access
3. **Fail Secure** — Deny by default
4. **Defense in Depth** — Multiple layers
5. **Separation of Duties** — No single person controls all
6. **Keep it Simple** — Complexity is the enemy
7. **Fix Securely** — Patch ASAP
8. **Zero Trust** — Never trust, always verify
