import time
import random

def generate_network_traffic():
    protocols = ["TCP", "UDP", "ICMP", "HTTP"]
    source_ips = ["192.168.1.15", "192.168.1.22", "185.22.44.10", "45.99.11.23", "10.0.0.5"]
    target_ports = [80, 443, 22, 23, 8080]
    
    packet = {
        "timestamp": time.time(),
        "source_ip": random.choice(source_ips),
        "destination_ip": "192.168.1.1",
        "protocol": random.choice(protocols),
        "port": random.choice(target_ports),
        "size_bytes": random.randint(40, 1500)
    }
    return packet

def check_for_alerts(packet):
    if packet["port"] == 23:
        print(f" [ALARM] KRİTİK TEHDİT -> Kaynak: {packet['source_ip']} güvensiz TELNET (Port 23) kapısını zorluyor!")
        return True
        
    elif packet["port"] == 22 and packet["source_ip"] not in ["192.168.1.15", "192.168.1.22"]:
        print(f" [UYARI] ŞÜPHELİ ERİŞİM -> Dış Kaynak {packet['source_ip']} SSH (Port 22) yönetim paneline bağlanmaya çalışıyor!")
        return True
        
    elif packet["size_bytes"] > 1200 and packet["source_ip"].startswith("185."):
        print(f" [ALARM] VERİ SIZINTISI ŞÜPHESİ -> Kara listedeki {packet['source_ip']} üzerinden {packet['size_bytes']} Bayt büyüklüğünde anormal veri akışı!")
        return True
        
    return False

if __name__ == "__main__":
    print("==================================================")
    print(" 2. GÜN: AKILLI IDS RADARI AKTİF EDİLDİ...")
    print("Filtre kuralları devrede... (Durdurmak için: Ctrl + C)")
    print("==================================================\n")
    
    try:
        for i in range(1, 21):
            packet = generate_network_traffic()
            alert_triggered = check_for_alerts(packet)
            
            if not alert_triggered:
                print(f"[{i}] Normal Trafik -> Kaynak: {packet['source_ip']} | Port: {packet['port']} | Boyut: {packet['size_bytes']} Bayt")
            
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        print("\n Kalkan emniyetli şekilde kapatıldı.")