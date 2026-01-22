Python 3.12.4 (tags/v3.12.4:8e8a4ba, Jun  6 2024, 19:30:16) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
import os

DOSYA_ADI = "gorevler.txt"

# --- DOSYA İŞLEMLERİ ---
def dosya_oku():
    if not os.path.exists(DOSYA_ADI):
        return []
    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            return [satir.strip() for satir in dosya.readlines()]
    except Exception as e:
        print(f"Dosya okuma hatası: {e}")
        return []

def dosya_kaydet(gorevler):
    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            for gorev in gorevler:
                dosya.write(gorev + "\n")
    except Exception as e:
        print(f"Dosya kaydetme hatası: {e}")

# --- GÖREV İŞLEMLERİ ---
def gorev_listele(gorevler):
    if not gorevler:
        print("\n[!] Liste şu an boş.")
    else:
        print("\n--- MEVCUT GÖREVLER ---")
        for i, gorev in enumerate(gorevler, 1):
            print(f"{i}. {gorev}")

def gorev_ekle(gorevler):
    yeni = input("Yeni görev: ").strip()
    if yeni:
        gorevler.append(yeni)
        dosya_kaydet(gorevler)
        print("[+] Görev eklendi.")
    else:
        print("[!] Hata: Boş görev girilemez!")

def gorev_sil(gorevler):
    gorev_listele(gorevler)
    if not gorevler: return
    try:
        no = int(input("Silinecek numara: "))
        if 1 <= no <= len(gorevler):
            silinen = gorevler.pop(no - 1)
            dosya_kaydet(gorevler)
            print(f"[-] '{silinen}' silindi.")
        else:
            print("[!] Geçersiz numara!")
...     except ValueError:
...         print("[!] Lütfen sayı girin!")
... 
... def gorev_duzenle(gorevler):
...     gorev_listele(gorevler)
...     if not gorevler: return
...     try:
...         no = int(input("Düzenlenecek numara: "))
...         if 1 <= no <= len(gorevler):
...             yeni = input("Yeni metin: ").strip()
...             if yeni:
...                 gorevler[no - 1] = yeni
...                 dosya_kaydet(gorevler)
...                 print("[*] Güncellendi.")
...             else:
...                 print("[!] Boş metin girilemez!")
...         else:
...             print("[!] Geçersiz numara!")
...     except ValueError:
...         print("[!] Lütfen sayı girin!")
... 
... # --- ANA MENÜ ---
... def ana_menu():
...     gorevler = dosya_oku()
...     while True:
...         print("\n1. Listele | 2. Ekle | 3. Düzenle | 4. Sil | 5. Çıkış")
...         secim = input("Seçiminiz: ")
... 
...         if secim == "1": gorev_listele(gorevler)
...         elif secim == "2": gorev_ekle(gorevler)
...         elif secim == "3": gorev_duzenle(gorevler)
...         elif secim == "4": gorev_sil(gorevler)
...         elif secim == "5":
...             print("Güle güle!"); break
...         else:
...             print("[!] 1-5 arası seçim yapın.")
... 
... # Uygulamayı başlat
... if __name__ == "__main__":
