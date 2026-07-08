# 📡 Network Sniffing

## Apa itu?
Menangkap dan menganalisis paket data yang lewat di jaringan.

## Analogi
Duduk di kantor pos, baca SEMUA surat yang lewat — termasuk yang diamplop!

## Tools

### tcpdump
```bash
# Capture semua traffic
tcpdump -i eth0

# Filter HTTP
tcpdump -i eth0 port 80

# Save ke file
tcpdump -i eth0 -w capture.pcap
```

### Wireshark
- GUI-based packet analyzer
- Bisa filter by protocol, IP, port
- Reconstruct TCP streams

### Bettercap (MITM)
```bash
# ARP spoofing
bettercap -iface eth0
> arp.spoof on
> net.probe on
```

## Pertahanan
- ✅ **HTTPS Everywhere** — enkripsi traffic
- ✅ **VPN** — enkripsi semua traffic
- ✅ **802.1X** — network access control
- ✅ **Switch security** — Dynamic ARP Inspection
