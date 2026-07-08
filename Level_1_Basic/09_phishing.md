# 🎭 Phishing

## Apa itu?
Buat website/komunikasi PALSU yang meniru asli untuk mencuri data sensitif (password, kartu kredit).

## Analogi
Bikin warteg palsu yang persis sama — pelanggan kasih uang ke kamu, bukan ke pemilik asli!

## Jenis Phishing

| Jenis | Target | Contoh |
|-------|--------|--------|
| **Email** | Massal | "Akun Anda terkunci, klik link" |
| **Spear** | Spesifik | Email dari "bos" minta transfer |
| **Whaling** | CEO/CFO | "Invoice mendesak dari vendor" |
| **Vishing** | Telepon | "Dari bank, minta PIN anda" |
| **Smishing** | SMS | "Paket anda sudah tiba" |

## Cara Kerja
1. Clone website asli (login page bank/toko)
2. Hosting di domain mirip (go0gle.com)
3. Kirim link ke korban
4. Korban login → data masuk ke attacker
5. Redirect ke website asli → korban gak curiga!

## Pertahanan
- ✅ **Cek URL** — pastikan domain bener
- ✅ **2FA** — password saja tidak cukup
- ✅ **Email filtering** — SPF, DKIM, DMARC
- ✅ **Security awareness training**
