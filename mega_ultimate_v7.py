import socket
import time
import random
import string
import hashlib
import subprocess

def save_history(haja):
    f = open("history.txt", "a")
    f.write(haja + "\n")
    f.close()

def show_history():
    print("\n--- 10. HISTORY DYALEK ---")
    try:
        f = open("history.txt", "r")
        print(f.read())
        f.close()
    except:
        print("Ba9i makayn walo!")

def check_sites():
    print("\n--- 1. SITE CHECKER ---")
    sites = input("Sites mfar9in b , : ").split(",")
    for site in sites:
        site = site.strip()
        if not site: continue
        try:
            ip = socket.gethostbyname(site)
            start = time.time()
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(3); s.connect((site, 80))
            ms = round((time.time()-start)*1000)
            print(f"{site} -> KHEDDAM ✅ | {ip} | {ms} ms"); s.close()
            save_history(f"Check site {site} KHEDDAM")
        except: print(f"{site} -> TAYAH ❌")

def check_password():
    print("\n--- 2. PASSWORD CHECKER ---")
    p = input("Dkhel password wahmi: ")
    pts = 0
    if len(p) >= 8: pts += 2
    if any(c.isdigit() for c in p): pts += 2
    if any(c.isupper() for c in p): pts += 2
    if any(c.islower() for c in p): pts += 1
    if any(c in "!@#$%^&*" for c in p): pts += 3
    print("No9ta:", pts, "/ 10")
    save_history(f"Check password No9ta {pts}/10")

def gen_password():
    print("\n--- 3. PASSWORD GENERATOR ---")
    tol = int(input("Tol? Mithal 12: "))
    horof = string.ascii_letters + string.digits + "!@#$%^&*"
    print("Password jdid:", "".join(random.choice(horof) for i in range(tol)))
    save_history("Genera password jdid")

def check_link():
    print("\n--- 4. FAKE LINK DETECTOR ---")
    link = input("Lsa9 lien hna: ").lower()
    khatar = 0
    if "@" in link: print("Fih @ ❌"); khatar += 2
    if link.count("-") >= 3 or link.count(".") >= 4: print("Fih bzaf - wla . ❌"); khatar += 2
    for m in ["faceb00k","facebok","instagrm","go0gle","whatsap","paypa1","amzon","netf1ix","tikt0k"]:
        if m in link: print(f"Kaytchabah l site kbir: {m} ❌"); khatar += 4
    if link.startswith("http://"): print("http machi https ❌"); khatar += 1
    elif link.startswith("https://"): print("https mzyan ✅")
    for g in ["free","win","gift","prize","verify","urgent","login-now","confirm"]:
        if g in link: print(f"Fih kalma dyal lghoch: {g} ❌"); khatar += 2; break
    print("No9ta lkhatar:", khatar, "/ 10")
    save_history(f"Check link Khatar {khatar}/10")

def scan_ports():
    print("\n--- 5. PORT SCANNER ---")
    target = input("Dkhel site wla IP: ").strip()
    ports = {21:"FTP",22:"SSH",23:"Telnet",80:"HTTP",443:"HTTPS",3306:"MySQL",8080:"Web badiil"}
    for port, charh in ports.items():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM); s.settimeout(1)
        try: s.connect((target, port)); print(f"Port {port} -> MAHLOUL ✅ | {charh}"); s.close()
        except: print(f"Port {port} -> MSDOUD ❌")
    save_history(f"Scan ports {target}")

def check_hash():
    print("\n--- 6. HASH CHECKER ---")
    print("ATTENTION: Jareb ghir password wahmi!")
    common = ["123456","123456789","12345","password","qwerty","12345678","111111","123123","1234","admin","letmein","welcome","monkey","dragon","football","mohamed","maroc","1234567"]
    p = input("Dkhel password WAHMI: ")
    print("Hash dyalek:"); print(hashlib.sha256(p.encode()).hexdigest())
    print("KHATAR! ⛔ Kayn f liste lmashora!" if p.lower() in common else "MZYAN ✅ Makaynch f liste lmashora")
    save_history("Check hash")

def wifi_scanner():
    print("\n--- 7. WIFI SCANNER ---")
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try: s.connect(("8.8.8.8", 80)); my_ip = s.getsockname()[0]; s.close()
    except: my_ip = "192.168.1.100"
    print(f"IP dyalek: {my_ip}")
    base = ".".join(my_ip.split(".")[:3]) + "."
    print(f"Kan9albo f: {base}1 -> {base}254 ... Tsna chwiya")
    found = 0
    for i in range(1, 255):
        ip = base + str(i)
        r = subprocess.run(["ping","-c","1","-W","1",ip], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode == 0:
            found += 1
            print(f"{ip} -> HADA NTA ✅" if ip == my_ip else f"{ip} -> Jihaz l9inah! 📱💻")
    print(f"Salina! L9ina {found} dyal l ajhiza.")
    save_history(f"WiFi Scanner L9a {found} ajhiza")

def guess_number():
    print("\n--- 8. HZAR RA9M ---")
    secret = random.randint(1, 100); tries = 0
    print("Khebit ra9m bin 1 w 100!")
    while True:
        try: guess = int(input("Dkhel ra9m dyalek: "))
        except: print("Dkhel ghir ra9m!"); continue
        tries += 1
        if guess == secret:
            print(f"BRAVO! 🎉 L9itih f {tries} dyal lmohawalat!")
            save_history(f"Rbeh f Hzar Ra9m f {tries} mohawalat")
            break
        elif guess < secret: print("Tle3 lfo9! ⬆️")
        else: print("Hbet lteht! ⬇️")

def rock_paper():
    print("\n--- 9. HJRA WAR9A M9ASS ---")
    print("Khtar: hjra / war9a / m9ass / khrouj")
    sn = sa = 0
    while True:
        nta = input("Nta: ").lower().strip()
        if nta == "khrouj": break
        if nta not in ["hjra","war9a","m9ass"]: print("Khtar ghir hjra, war9a, m9ass!"); continue
        ana = random.choice(["hjra","war9a","m9ass"]); print(f"Ana: {ana}")
        if nta == ana: print("Ta3adol! 🤝")
        elif (nta=="hjra" and ana=="m9ass") or (nta=="m9ass" and ana=="war9a") or (nta=="war9a" and ana=="hjra"):
            print("Rbehti nta! 🎉"); sn += 1
        else: print("Rbeht ana! 😈"); sa += 1
        print(f"Nta: {sn} - Ana: {sa}\n")
    print(f"Natija: Nta {sn} - Ana {sa}")
    save_history(f"Hjra War9a M9ass Nta {sn} - Ana {sa}")

def calculatrice():
    print("--- 11. CALCULATRICE ---")
    try:
        a=float(input("Ra9m lwl: "))
        op=input("3alama: ")
        b=float(input("Ra9m tani: "))
        if op=="+": print("Natija:",a+b)
        elif op=="-": print("Natija:",a-b)
        elif op=="*": print("Natija:",a*b)
        elif op=="/": print("Natija:",a/b)
        else: print("3alama ghalta")
    except: print("Ktbti chi haja ghalta")

def msa7_history():
    open("history.txt","w").write("")
    print("History tms7at")

while True:
    print("\n=== MEGA ULTIMATE V7 by Mohamed 👑 ===")
    print("--- ADWAT ---")
    print("1. Check Sites")
    print("2. Check Password")
    print("3. Generate Password")
    print("4. Fake Link Detector")
    print("5. Port Scanner")
    print("6. Hash Checker")
    print("7. WiFi Scanner")
    print("--- AL3AB ---")
    print("8. Hzar Ra9m")
    print("9. Hjra War9a M9ass")
    print("10. Chof History")
    print("11. Calculatrice")
    print("12. Msa7 History")
    print("0. Khrouj")
    k = input("Khtiyar dyalek: ")
    if k == "1": check_sites()
    elif k == "2": check_password()
    elif k == "3": gen_password()
    elif k == "4": check_link()
    elif k == "5": scan_ports()
    elif k == "6": check_hash()
    elif k == "7": wifi_scanner()
    elif k == "8": guess_number()
    elif k == "9": rock_paper()
    elif k == "10": show_history()
    elif k == "11": calculatrice()
    elif k == "12": msa7_history()
    elif k == "0": print("Bslama Mohamed! 👋"); break
    else: print("Khtiyar ghalat!")
