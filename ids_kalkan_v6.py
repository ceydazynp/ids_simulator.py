import time
from datetime import datetime
FIREWALL_RULES = {
    "max_safe_size": 1500,
     "blacklisted_ip":["185.190.21.4"]
}
test_packets = [
    {"ip": "192.168.1.5" , "size": 1000},
    {"ip": "185.190.21.4", "size": 1200},
    {"ip": "192.168.1.20", "size": 1800},
    {"ip": "10.0.0.15", "size": 900},
    {"ip": "185.190.21.4", "size": 2200},
    {"ip": "192.168.1.50", "size": 1100}
]
istatistik = {
    "toplam": 0,
    "izin_verilen": 0,
    "kara_liste_engeli" : 0,
    "boyut_engeli": 0
}
def log_yaz(mesaj, mod="a"):
    
    with open("guvenlik_logu.txt", mod, encoding="utf-8") as log_dosyasi:
        log_dosyasi.write(mesaj + "\n")
def paket_analiz_et(packet):
    
    ip = packet["ip"]
    size =packet["size"]
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    istatistik["toplam"] += 1
    if ip in FIREWALL_RULES["blacklisted_ip"]:
        istatistik["kara_liste_engeli"] += 1
        mesaj =f"[ENGEL-SIZMA]: {ip} KARA LİSTEDE!"
        print("  " + mesaj)
        log_yaz(f"[{zaman}] {mesaj}")
    elif size > FIREWALL_RULES["max_safe_size"]:
        istatistik["boyut_engeli"] += 1
        mesaj = f"[ENGEL-TAŞMA]: Sınır aşıldı ({size} bytes)!"
        print(" " + mesaj)
        log_yaz(f"[{zaman}] {mesaj}")
    else:
        istatistik["izin_verilen"] += 1 
        print(f"[GEÇİŞ İZİNLİ]: {size} bytes güvenli.")
def ozet_rapor_yazdir():
    
    rapor =f"""
SİSTEM ÖZET RAPORU
--------------------------------------------------
Toplam İnceleme   : {istatistik['toplam']} Paket
 Güvenli Geçiş  : {istatistik['izin_verilen']}
 Kara Liste Engeli: {istatistik['kara_liste_engeli']}
 Boyut Aşımı    : {istatistik['boyut_engeli']}
==================================================
"""
    print(rapor)
    zaman = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_yaz(f"\n[{zaman}] Rapor Oluşturuldu:\n" + rapor)
try:
    print("SİBER KALKAN AKTİF EDİLDİ...")
    print("=" * 60)
    baslangic_mesaji =(
        "=== SİBER KALKAN GÜVENİL ALARM GÜNLÜĞÜ ===\n"
        f"İzleme Başlangıcı: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    )
    log_yaz(baslangic_mesaji, mod="w")
    for i, packet in enumerate(test_packets, 1):
        print(f"🔄 [{i}/{len(test_packets)}] Paket Analiz Ediliyor... Kaynak: {packet['ip']}")
        paket_analiz_et(packet)
        time.sleep(1)
        print("-" * 50)
    ozet_rapor_yazdir()
except KeyboardInterrupt: 
    print("\n [ACİL STOP] KORUMA SİGORTASI TETİKLENDİ!")
    ozet_rapor_yazdir()