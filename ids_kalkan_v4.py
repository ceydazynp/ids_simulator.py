import time
FIREWALL_RULES = {
    "max_safe_size": 1500,
    "blacklisted_ip ": ["185.190.21.4"]
}
test_packets = [
    {"ip": "192.168.1.5" , "size": 1000},
    {"ip": "185.190.21.4", "size": 2000},
    {"ip": "192.168.1.20", "size": 1800},
    {"ip": "10.0.0.15", "size": 900},        
    {"ip": "185.190.21.4", "size": 2200},    
    {"ip": "192.168.1.50", "size": 1100}
]
try:
    print("SİBER KALKAN AKTİF EDİLDİ... AKIŞ İZLENİYOR..")
    print("SİSTEMİ DURDURMAK İÇİN CTRL + C TUŞLARINA BASINIZ.")
    print("=" *60)
    for i, packet in  enumerate(test_packets,1):
        current_ip = packet["ip"]
        current_size = packet["size"]
        print(f" [{i}/6] Paket Analiz ediliyor... Kaynak : {current_ip}") 
        if current_ip in FIREWALL_RULES["blacklisted_ip "]:
           print(f" [Engel -Kara Liste] : {current_ip} adresi bloklandı! Sızma engellendi.")
        elif current_size > FIREWALL_RULES["max_safe_size"]:
            print(f" [Engel - Boyut] : Limit Aşıldı! {current_size} bytes) Paket Engellendi.")
        else:
            print(" [İzin Verildi] : Paket Güvenli, Geçis Başarılı.")
        time.sleep(1)
        print("-" * 50) 
except KeyboardInterrupt:
    print("\n Koruma Sigortası Tetiklendi!")
    print("Sistem güvenli şekilde kapatıldı.")