# 📡 IoT Hacking

## Apa itu?
Hacking perangkat IoT — CCTV, smart home, router, wearable devices.

## Analogi
Smart lock di pintu rumah → kalau ada lubang di firmware → siapa saja bisa buka pintu dari jarak jauh!

## Serangan

| Target | Serangan | Tools |
|--------|----------|-------|
| **Router** | Default creds, firmware analysis | Shodan, binwalk |
| **CCTV** | RTSP stream hijack | ONVIF Scanner |
| **Smart Home** | MQTT sniffing | Mosquitto, MQTT Explorer |
| **Bluetooth** | Bluejacking, Bluesnarfing | Ubertooth, BTScanner |

## Tools
- **Shodan** — Search engine for IoT
- **binwalk** — Firmware analysis
- **Ghidra** — Firmware reverse engineering
- ** rtl-sdr** — Software defined radio

## Pertahanan
- ✅ Change default passwords
- ✅ Update firmware regularly
- ✅ Network segmentation (IoT di VLAN terpisah)
- ✅ Disable unused services
