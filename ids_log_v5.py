import time
from datetime import datetime 
FIREWALL_RULES = {
    "maxe_safe_size": 1500,
    "blacklisted_ip": ["185.190.21.4"]
}
test_packets = [
    {"ip": "192.168.1.5","size": 1000},
    {"ip": "185.190.21.4","size": 1200},
    {"ip": "192.168.1.20", "size": 1800},    
    {"ip": "10.0.0.15", "size": 900},        
    {"ip": "185.190.21.4", "size": 2200},    
    {"ip": "192.168.1.50", "size": 1100}  

]
try:
    print(" LOG DESTEKLİ SİBER KALKAN AKTİF EDİLDİ...")
    print("=" * 60)
    with open("guvenlık_logu.txt","w", encoding="utf-8") as log_dosyasi:
        log_dosyasi.write("=== SİBER KALKAN GÜVENLİK ALARM GÜNLÜĞÜ ===\n")
        log_dosyasi.write(f"İzleme Başlangıcı: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        log_dosyasi.write("=" * 50 + "\n\n")
    for i, packet in enumerate(test_packets, 1):
        current_ip = packet["ip"]
        current_size = packet["size"]
        print(f" [{i}/6] Paket Analiz Ediliyor... Kaynak: {current_ip}")
        zaman_damgasi = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if current_ip  in FIREWALL_RULES["blacklisted_ip"]:
            mesaj = f" [ENGEL - SIZMA]: {current_ip} KARA LİSTEDE!"
            print("   " + mesaj)
            with open("guvenlik_logu.txt" , "a" , encoding="utf-8") as log_dosyasi:
                log_dosyasi.write(f"[{zaman_damgasi}] {mesaj}\n")
        elif current_size > FIREWALL_RULES["maxe_safe_size"]:
            mesaj = f" [ENGEL - TAŞMA]: Sınır aşıldı ({current_size} bytes)!"
            print("   " + mesaj)
            with open("guvenlik_logu.txt", "a", encoding="utf-8") as log_dosyasi:
                log_dosyasi.write(f"[{zaman_damgasi}] {mesaj}\n")
        else:
            print(f"[GEÇİŞ İZİNLİ]. {current_size} bytes güvenli.")
        time.sleep(1)
        print("-" * 50)
except KeyboardInterrupt:
        print("\n [ACİL STOP] KORUMA SİGORTASI TETİKLENDİ!")
    
