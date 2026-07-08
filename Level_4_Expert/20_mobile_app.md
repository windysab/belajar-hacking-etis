# 📱 Mobile App Hacking

## Apa itu?
Analisis & eksploitasi aplikasi mobile (Android/iOS) untuk menemukan celah keamanan.

## Tools

### Decompilation
- **JADX** — Android APK → Java source
- **apktool** — Decompile & rebuild APK
- **Ghidra** — Analyze native code (SO files)

### Dynamic Analysis
- **Frida** — Runtime hooking & injection
- **Objection** — Runtime mobile exploration
- **Burp Suite** — Intercept HTTP traffic

### Android Pentest
```bash
# Decompile
jadx -d output/ app.apk

# Intercept traffic (Android)
# Settings → WiFi → Proxy → PC_IP:8080

# Root detection bypass
# Search for "isRooted" in decompiled code
```

## Pertahanan
- ✅ **SSL Pinning**
- ✅ **Code obfuscation** (ProGuard)
- ✅ **Root/Jailbreak detection**
- ✅ **Certificate pinning**
- ✅ **Secure local storage**
