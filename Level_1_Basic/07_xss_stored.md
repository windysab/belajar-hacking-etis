# 📌 XSS Stored (Persistent)

## Apa itu?
Script jahat disimpan di DATABASE dan ditampilkan ke SEMUA user yang mengakses halaman.

## Analogi
XSS Reflected = nembak panah ke 1 orang.
XSS Stored = **menaruh racun di sumur umum** — semua yang minum kena!

## Praktek di DVWA

### Step 1: Login → Buka XSS (Stored) menu — Guestbook
### Step 2: Inject ke Guestbook
- Name: `Hacker`
- Message: `<script>alert('XSS Stored!')</script>`
- Submit

### Step 3: Setiap kali ada yang buka Guestbook...
Script jalan di browser mereka! 😱

## Beda dengan Reflected

| | XSS Reflected | XSS Stored |
|---|---|---|
| **Penyimpanan** | URL parameter | Database |
| **Korban** | 1 orang (klik link) | SEMUA user |
| **Bahaya** | Sedang | **Sangat berbahaya** |

## Pertahanan
- ✅ **htmlspecialchars()** — encode semua output
- ✅ **Content Security Policy (CSP)**
- ✅ **Sanitize input sebelum disimpan ke DB**
