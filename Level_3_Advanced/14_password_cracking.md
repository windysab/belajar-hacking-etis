# 🔑 Password Cracking

## Apa itu?
Memecahkan password hash menjadi plaintext.

## Analogi
Kamu punya foto buram dari tulisan rahasia. Kamu coba cocokkan dengan semua font yang ada sampai ketemu!

## Jenis Hash

| Hash | Keamanan | Status |
|------|----------|--------|
| MD5 | ⚠️ Lemah | ❌ JANGAN pakai |
| SHA1 | ⚠️ Lemah | ❌ Deprecated |
| SHA256 | ✅ Cukup | ⚠️ Perlu salt |
| bcrypt | ✅ Kuat | ✅ Rekomendasi |
| argon2 | ✅✅ Sangat kuat | ✅ Best practice |

## Tools

### Hashcat (GPU)
```bash
# Crack MD5
hashcat -m 0 hash.txt rockyou.txt

# Crack bcrypt
hashcat -m 3200 hash.txt rockyou.txt
```

### John the Ripper
```bash
# Auto-detect hash type
john hash.txt

# Dengan wordlist
john --wordlist=rockyou.txt hash.txt
```

### Online
- CrackStation.net
- hashes.com

## Pertahanan
- ✅ bcrypt/scrypt (bukan MD5!)
- ✅ Salted passwords
- ✅ Slow hash (cost factor tinggi)
