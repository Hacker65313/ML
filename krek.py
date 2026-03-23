import os
import time
import random

# warna terminal
R = "\033[1;31m"
G = "\033[1;32m"
Y = "\033[1;33m"
C = "\033[1;36m"
W = "\033[0m"

def clear():
    os.system("clear")

def banner():
    print(C + r"""
███╗   ███╗███████╗     ██╗ █████╗ ██╗    ██╗ █████╗ 
████╗ ████║██╔════╝     ██║██╔══██╗██║    ██║██╔══██╗
██╔████╔██║█████╗       ██║███████║██║ █╗ ██║███████║
██║╚██╔╝██║██╔══╝  ██   ██║██╔══██║██║███╗██║██╔══██║
██║ ╚═╝ ██║███████╗╚█████╔╝██║  ██║╚███╔███╔╝██║  ██║
╚═╝     ╚═╝╚══════╝ ╚════╝ ╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝
""" + W)
    print(G + "   >>> ML & FF Account Simulator <<<" + W)
    print(Y + "   Author : MasJawa" + W)
    print(Y + "   IG     : fendipendol65\n" + W)

def loading(text):
    for i in range(4):
        print(C + f"{text}{'.'*i}" + W)
        time.sleep(0.5)

def fake_brute(email):
    print(G + f"\n[+] Target Gmail : {email}" + W)
    time.sleep(1)

    loading("[+] Connecting to server")
    loading("[+] Bypassing security")
    loading("[+] Injecting payload")

    print(R + "\n[!] Starting brute force attack...\n" + W)

    for i in range(15):
        pwd = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz123456789') for _ in range(8))
        print(Y + f"[-] Trying password: {pwd}" + W)
        time.sleep(0.2)

    # password random tapi dianggap "ketemu"
    final_pwd = ''.join(random.choice('abcdef123456789') for _ in range(8))

    print(G + "\n[+] Password ditemukan!" + W)
    print(G + f"[+] Gmail   : {email}" + W)
    print(G + f"[+] Password: {final_pwd}" + W)

    print(C + "\n[✓] Password berhasil diambil, silahkan login akun\n" + W)

def main():
    clear()
    banner()

    email = input(G + "[?] Masukkan Gmail Target: " + W)

    if "@" not in email:
        print(R + "\n[!] Format email tidak valid!" + W)
        return

    fake_brute(email)

if __name__ == "__main__":
    main()
