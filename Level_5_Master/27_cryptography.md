# 🔐 Cryptography

## Apa itu?
Seni mengamankan data dengan sandi — dan memecahkannya!

## Jenis

| Jenis | Contoh | Karakteristik |
|-------|--------|---------------|
| **Symmetric** | AES, DES | Satu kunci encrypt + decrypt |
| **Asymmetric** | RSA, ECC | Dua kunci (publik + privat) |
| **Hashing** | SHA256, bcrypt | Satu arah, gak bisa di-reverse |

## Tools

```bash
# Hashcat — GPU crack
hashcat -m 0 hash.txt rockyou.txt     # MD5
hashcat -m 1800 hash.txt rockyou.txt  # bcrypt

# John the Ripper
john --wordlist=rockyou.txt hash.txt

# CyberChef — Swiss army knife
# thecyberchef.org

# OpenSSL
openssl enc -aes-256-cbc -in plain.txt -out enc.txt
```

## Pertahanan
- ✅ bcrypt/scrypt (bukan MD5!)
- ✅ Salted passwords
- ✅ HTTPS everywhere
- ✅ AES-256 for data at rest
