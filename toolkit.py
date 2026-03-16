import os
import socket
import requests

def banner():
    os.system("clear")
    print("FOX PENTEST TOOLKIT")
    print("DEV PK\n")

def dns_lookup():
    domain = input("Enter domain: ")
    ip = socket.gethostbyname(domain)
    print("IP Address:", ip)

def whois_lookup():
    domain = input("Enter domain: ")
    os.system(f"whois {domain}")

def port_scan():
    ip = input("Enter IP: ")
    os.system(f"nmap {ip}")

def http_header():
    site = input("Enter website: ")
    r = requests.get("http://" + site)
    print(r.headers)

while True:

    banner()

    print("""
1 DNS Lookup
2 Whois Lookup
3 Port Scan
4 HTTP Header
5 Exit
""")

    choice = input("FOX >> ")

    if choice == "1":
        dns_lookup()

    elif choice == "2":
        whois_lookup()

    elif choice == "3":
        port_scan()

    elif choice == "4":
        http_header()

    elif choice == "5":
        break

    input("Press Enter...")
