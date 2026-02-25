import os
import sys

C = '\033[96m'
G = '\033[92m'
R = '\033[91m'
Y = '\033[93m'
B = '\033[1m'
X = '\033[0m' 


BANNER = r"""
   _____       __               __  __           
  / ___/__  __/ /_  ____  ___  / /_/ /____  _____
  \__ \/ / / / __ \/ __ \/ _ \/ __/ __/ _ \/ ___/
 ___/ / /_/ / /_/ / / / /  __/ /_/ /_/  __/ /    
/____/\__,_/_.___/_/ /_/\___/\__/\__/\___/_/     
                                                 
   ______               _____     __    __
  / ____/_  ___________|__  /____/ /___/ /
 / /   / / / / ___/ ___//_ </ __  / __  / 
/ /___/ /_/ / /  (__  )__/ / /_/ / /_/ /  
\____/\__,_/_/  /____/____/\__,_/\__,_/   
 
"""

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def bina(ip):
    bits = ""
    
    for i in range(31, -1, -1):
        if ip & (1 << i):
            bits += "1"
        else:
            bits += "0"
        
        if i%8 == 0 and i!=0:
            bits += "."
    return bits

def cidr_bin(c): 
    bits = ""

    for i in range (0, 32, 1):
        if i < c:
            bits += "1"
        else: 
            bits += "0"
        
        if (i+1)%8 == 0 and i!=31:
            bits += "."
    return bits

def int_to_ip(ip_int):
    return f"{(ip_int >> 24) & 255}." \
           f"{(ip_int >> 16) & 255}." \
           f"{(ip_int >> 8) & 255}." \
           f"{ip_int & 255}"

def hosts(cidr):
    total_Hosts = 2 ** (32-cidr) 
    return total_Hosts

def get_class(first_octet):
    if 1 <= first_octet <= 126:
        return "Clase A"
    elif 128 <= first_octet <= 191:
        return "Clase B"
    elif 192 <= first_octet <= 223:
        return "Clase C"
    else:
        return "Desconocida"

def get_broadcast(network_id, cidr):
    mask = (0xFFFFFFFF << (32 - cidr)) & 0xFFFFFFFF
    broadcast = network_id | (~mask & 0xFFFFFFFF)
    return broadcast

def main():
    clear()
    print(C + B + BANNER + X)
    print (f"{G} [Manual Subnetting Tool] {X}\n")
    
    print(f"{B}{Y}┌──({G}root@subnetter{Y})-[{C}~{Y}]{X}")
    target = input(f"{B}{Y}└─#{X} Ingresa IP/CIDR (ej: 192.168.1.0/24); ")

    print(f"{B}{C}[*] Iniciando calculo de bits...{X}\n")

    part = target.split('/')
    ip_str = part[0]
    cidr = int(part[1])

    oct_str = ip_str.split('.')

    o = [int(x) for x in oct_str]
    ip = (o[0] << 24 | o[1] << 16 | o[2] << 8 | o[3])


    
    print(f"{B}{G}╔════════════════════════════════════════════════════╗{X}")
    print(f"{B}{G}║              REPORTE SUB-RED REALIZADO             ║")
    print(f"{B}{G}╠════════════════════════════════════════════════════╣{X}")



    #print(cidr_bin(cidr))
    binIP = bina(ip)
    #print(binIP)
    
    one = cidr_bin(cidr)
    two = bina(ip)

    mask_int = int(one.replace(".", ""), 2)
    ip_int = int(two.replace(".",""), 2)
    
    
    network_id = ip_int & mask_int
    #print(network_id)
    res_CIDR = bina(network_id)
    #print(res_CIDR)
    

    mask = (0xFFFFFFFF << (32 - cidr)) & 0xFFFFFFFF

    first_octet = o[0]
    
    
    broadcast = get_broadcast(network_id, cidr)
    

    h = str(hosts(cidr))
    h1 = str(hosts(cidr)-2)

    print(f"{G}║ {B}{C}Network ID:{X}     {int_to_ip(network_id).ljust(34)} {G}║{X}")
    print(f"{G}║ {B}{C}Broadcast:{X}      {int_to_ip(broadcast).ljust(34)} {G}║{X}")
    print(f"{G}║ {B}{C}Máscara:{X}        {int_to_ip(mask).ljust(34)} {G}║{X}")
    print(f"{G}║ {B}{C}Clase:{X}          {get_class(first_octet).ljust(34)} {G}║{X}")
    print(f"{G}║ {B}{C}Hosts:{X}          {h.ljust(34)} {G}║{X}")
    print(f"{G}║ {B}{C}Hosts dispo:{X}    {h1.ljust(34)} {G}║{X}") 

    print(f"{B}{G}╚════════════════════════════════════════════════════╝{X}")
    


if __name__ == "__main__":
    main()



