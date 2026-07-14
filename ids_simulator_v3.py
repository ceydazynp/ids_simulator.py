import time 
FIREWALL_RULES = {
    "max_safe_size" : 1500,
    "blacklisted_ip" : ["185.190.21.4"]
}
try:
    print("IDS FİLTRE SİSTEMİ BAŞLATILDI. AKIŞ İZLENİYOR...")
    print("SİSTEMİ DURDURMAK İÇİN KLAVYEDEN CTR+C TUŞLARINA BASINIZ.")
    print("=" *60)
    for i in range(1,7):
        current_packet_size = 800 +(i * 200)
        print(f"sinyal {i} ölçülüyor... Giriş BOyutu: {current_packet_size} bytes")
        if current_packet_size > FIREWALL_RULES["max_safe_size"]:
            print(" (ALARM): AŞIRI BOYUT ALGILANDI! SİNYAL KESİLDİ!")
        else:
            print(" (normal): PAKET BOYUTU GÜVENLİ,GEÇİŞE İZİN VERİLDİ.")
        time.sleep(1)
        print("=" *40)
except KeyboardInterrupt:
        print("\nKORUMA SİGORTASI TETİKLENDİ.")
        print(" TUŞLARA BASILDI.SİSTEM GÜVENLİ BİR ŞEKİLDE KAPATILDI.")
        print("SİSTEM GÜVENLİ MODDA SONLANDIRILDI.")