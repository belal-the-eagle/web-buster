#!/usr/bin/python3
import sys , os
import pyfiglet
import requests
from colorama import Fore , Style
def banner():
    os.system("clear")
    ban = pyfiglet.figlet_format("Web-Buster v1.0")
    print(f"{Fore.CYAN}{ban}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}    Web-Buster v1.0 | Develpoped By : belal-the-eagle | Basic Brute-Forcer [directories only]{Style.RESET_ALL}")
def main():
    if len(sys.argv)!=3:
       print("")
       print(f"{Fore.RED}Usage :: ./Tool.py <url> <wordlist>")
       print(f"{Fore.GREEN}Example ./Tool.py https://domain.com common.txt{Style.RESET_ALL}")
       sys.exit()
    url = sys.argv[1]
    wordlist = sys.argv[2]
    print("")
    print(f"{Fore.WHITE}[ATTACK INFORMATION]")
    print(f"{Fore.MAGENTA}URL:{url}")
    print(f"wordlist:{wordlist}{Style.RESET_ALL}")
    print("")
    print(f"{Fore.GREEN}ATTACKING STARTED >>>{Style.RESET_ALL}")
    print("")
    x = 1
    with open(wordlist,"r")as file:
         lines = file.readlines()
         for line in lines:
             word = line.strip()
             full_url = url+"/"+word
             try:
                response = requests.get(full_url,timeout=5)
                if response.status_code == 200:
                   print(f"{Fore.GREEN}URL.{x} {response.status_code} OK | {full_url}{Style.RESET_ALL}")
                else :
                   print(f"{Fore.RED}URL.{x} {response.status_code} | {full_url}{Style.RESET_ALL}")  
             except Exception:
                 pass
             x +=1
if __name__=="__main__":
   banner()
   main()
