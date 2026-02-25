import sys, os, requests,json
from datetime import datetime 

ip_address=sys.argv[1]

def get_location(ip):
    try:
        response=request.get(f"http://ip-ai.com/json/{ip}").json()
        return response.get('country;'Unknow'), response.get('city','Unknow'
    except;
        return"Unknow", "Unknow"
country, city=get_location(ip_address)
os.system(f"sudo iptables -A INPUT -s {ip_adderss} -j DROP
log_entry={
     "ip" ip_adderss,
     "country": country,
     "city":c city
     "timestamp": datetime.now().strftime("%Y-%m-%d %H:%H:%S)
     }
     with open("attacks.json","a") as f:
         f.write(json.dumps(log_entry)+"|n"
     print(f[!] Bloklandi:{ip_adderss} ({country}, {city}"
     
      
