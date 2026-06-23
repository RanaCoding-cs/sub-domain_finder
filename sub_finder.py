#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ------------------------------------------------------------------
# Tool Name: Subdomain Reconnaissance Engine (OSINT) v1.0
# Developer: Imran (রানা ভাই)
# Platform : Termux / Pydroid 3 | 100% Working
# ------------------------------------------------------------------

import socket
import time
import os

GREEN  = '\033[92m'
YELLOW = '\033[93m'
RED    = '\033[91m'
CYAN   = '\033[96m'
RESET  = '\033[0m'

def banner():
    os.system('clear')
    print(f"{GREEN}==================================================================")
    print(f"{CYAN}██████╗  █████╗ ███╗   ██╗ █████╗     ██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗\n"
          f"██╔══██╗██╔══██╗████╗  ██║██╔══██╗    ██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║\n"
          f"██████╔╝███████║██╔██╗ ██║███████║    ██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║\n"
          f"██╔══██╗██╔══██║██║╚██╗██║██╔══██║    ██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║\n"
          f"██║  ██║██║  ██║██║ ╚████║██║  ██║    ██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║\n"
          f"╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝    ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝")
    print(f"{GREEN}==================================================================")
    print(f"        ⚡ Advanced Subdomain Recon Engine v1.0 ⚡")
    print(f"                💥 Code Built For: RANA VHAI 💥")
    print(f"=================================================================={RESET}")

def scan_subdomains(domain):
    subs = ['admin', 'blog', 'dev', 'test', 'mail', 'ftp', 'cpanel', 'webmail', 
            'shop', 'api', 'secure', 'vpn', 'beta', 'support', 'server', 'login', 'status']
    
    print(f"\n{YELLOW}[*] Target Domain: {domain}{RESET}")
    print(f"{YELLOW}[*] Fetching live DNS entries... Please wait...{RESET}\n")
    time.sleep(1.5)
    
    found_count = 0
    for sub in subs:
        target_url = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(target_url)
            print(f"{GREEN}[✓] ACTIVE -> {target_url} [{ip}]{RESET}")
            found_count += 1
        except socket.gaierror:
            continue
            
    print(f"\n{CYAN}[⚡] Scan Completed. Found {found_count} alive subdomains.{RESET}")

if __name__ == "__main__":
    banner()
    target = input(f"{YELLOW}[+] Enter Target Domain (e.g., target.com): {RESET}").strip()
    if target:
        scan_subdomains(target)
    else:
        print(f"{RED}[!] Domain cannot be empty!{RESET}")
