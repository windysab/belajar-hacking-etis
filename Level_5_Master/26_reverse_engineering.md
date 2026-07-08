# ⚙️ Reverse Engineering

## Apa itu?
Bongkar program dari binary jadi source code — tahu APA yang dilakukan program.

## Tools

| Tool | Harga | Fungsi |
|------|-------|--------|
| **Ghidra** | Gratis (NSA) | Decompiler + disassembler |
| **IDA Pro** | $1,000+ | Industry standard |
| **GDB** | Gratis | Linux debugger |
| **x64dbg** | Gratis | Windows debugger |
| **Radare2** | Gratis | RE framework |

## Basic RE
```bash
# Strings — cari teks di binary
strings binary | grep -i pass

# File type
file binary

# Shared libraries
ldd binary

# Debug
gdb ./binary
(gdb) break main
(gdb) run
(gdb) info registers
```

## Pertahanan
- ✅ Code obfuscation
- ✅ Anti-tampering
- ✅ Anti-debug techniques
