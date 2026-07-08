# 🏢 Active Directory Attack

## Apa itu?
Active Directory (AD) = "Direktori" semua user, komputer, hak akses di Windows. Kalau AD jatuh → SEMUA sistem company jatuh!

## Analogi
AD itu **receptionis gedung perkantoran**. Dia tahu siapa boleh masuk kamar mana. Kalau kamu hack receptionis → bisa masuk SEMUA kamar!

## Serangan Umum

| Serangan | Tools | Penjelasan |
|----------|-------|------------|
| **Kerberoasting** | Rubeus, Impacket | Crack service account passwords |
| **DCSync** | Mimikatz, Impacket | Replikasi password dari DC |
| **Golden Ticket** | Mimikatz | Forgery authentication token |
| **Pass-the-Hash** | Mimikatz | Login tanpa password, pakai hash |
| **LLMNR Poisoning** | Responder | Tangkap NTLM hash di jaringan |
| **BloodHound** | BloodHound | Visualisasi attack paths |

## Pertahanan
- ✅ Strong password policy
- ✅ Disable LLMNR/NetBIOS
- ✅ Monitor unusual authentication
- ✅ Tiered administration model
