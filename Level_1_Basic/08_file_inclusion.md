# 📂 File Inclusion (LFI/RFI)

## Apa itu?
**LFI (Local File Inclusion)** — membaca file dari server.
**RFI (Remote File Inclusion)** — memuat file dari URL eksternal.

## Analogi
Kamu ke perpustakaan: *"Tolong pinjami buku dari rak A"* → librarian ambil. Tapi kamu bilang: *"Oh iya, ambilkan juga buku dari rumah tetangga"* — kamu nyuruh ambil file dari luar!

## Praktek di DVWA

### Step 1: Login → Buka File Inclusion menu
### Step 2: Basic LFI
- Klik "File 1" → Lihat URL: `?page=include.php`
- Ganti: `?page=/etc/passwd`
- Hasil: Isi file `/etc/passwd` muncul! 💀

### Step 3: Path Traversal
- `?page=../../../../etc/passwd`
- Bypass filter `../` → `....//....//....//etc/passwd`

## Pertahanan
- ✅ **Whitelist file yang boleh diakses**
- ✅ **Jangan pakai user input untuk file path**
- ✅ **disable allow_url_include** di PHP
- ✅ **Chroot/Jail web server**
