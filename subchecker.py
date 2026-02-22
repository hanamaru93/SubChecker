#!/usr/bin/env python3
import requests
import argparse
from os import system
from datetime import datetime


def banner():
    banner = r"""
    

    ███████╗██╗   ██╗██████╗  ██████╗██╗  ██╗███████╗ ██████╗██╗  ██╗███████╗██████╗
    ██╔════╝██║   ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔════╝██║ ██╔╝██╔════╝██╔══██╗
    ███████╗██║   ██║██████╔╝██║     █████╔╝ █████╗  ██║     █████╔╝ █████╗  ██████╔╝
    ╚════██║██║   ██║██╔══██╗██║     ██╔═██╗ ██╔══╝  ██║     ██╔═██╗ ██╔══╝  ██╔══██╗
    ███████║╚██████╔╝██████╔╝╚██████╗██║  ██╗███████╗╚██████╗██║  ██╗███████╗██║  ██║
    ╚══════╝ ╚═════╝ ╚═════╝  ╚═════╝╚═╝  ╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝

                            ░▒▓█  S U B C H E C K E R  █▓▒░
                        >> validate()  >> filter()  >> dominate()
                        -----------------------------------------
                ===================== By Hanamaru ====================

    """
    print(banner)


def run_subfinder(domain):
    system(f"subfinder -d {domain} -nc -silent > subs.txt")


def load_subdomains():
    with open('./subs.txt', 'r') as f:
        subdomains_list = list(f)
    
    return subdomains_list


def subdomains_checker(subdomains):
    valid_subdomains = []

    for domain in subdomains:
        for scheme in ["http://", "https://"]:
            domain = domain.replace("\n", "")
            formated_domain = scheme + domain
            try:
                response = requests.get(formated_domain, timeout=5)
                if response.status_code < 500:
                    print(f"[{datetime.now()}] [+] Valid Subdomain: {domain}")
                    valid_subdomains.append(domain)
                else:
                    pass
            except requests.exceptions.RequestException:

                break
    
    print(f"[{datetime.now()}] [*] {len(valid_subdomains)} of {len(subdomains)} are valid!")

    return valid_subdomains


def write_valid_subdomains_in_file(subdomains):
    with open('./valid_subs.txt', 'w') as f:
        for subdomain in subdomains:
            f.write(f"{subdomain}\n")
    
    print(f"[{datetime.now()}] [*] New file with valid subdomains has been done.")

def main():
    banner()

    parser = argparse.ArgumentParser(
            prog='SubChecker',
            description='Automation tool to recon and validade subdomains'
            )

    parser.add_argument('-d', '--domain', help='example: --domain teste.com')
    
    args = parser.parse_args()
    domain = args.domain

    print(f"[{datetime.now()}] [*] Starting search subdomains  on subfinder ...")
    run_subfinder(domain)
    
    print(f"[{datetime.now()}] [*] Loading subdomains ...")
    subdomains_list = load_subdomains()

    print(f"[{datetime.now()}] [*] Checking if subdomains are valid ...")
    valid_list = subdomains_checker(subdomains_list)

    print(f"[{datetime.now()}] [*] Write a new outputfile with valid subdomains ....")
    write_valid_subdomains_in_file(valid_list)
    
    print(f"[{datetime.now()}]  Done.")

if __name__ == '__main__':
    main()
