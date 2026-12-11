"""Haftalık Soru Takip Programı
Programlamaya Giriş projesi için: günlük çözülen soru sayısını kaydeder,
haftalık toplam, hedef ve ilerleme durumunu gösterir.
Veriler soru_takip.json dosyasında saklanır.
"""
import json
import os
from datetime import date, datetime, timedelta

DOSYA = "soru_takip.json"
HAFTALIK_HEDEF = 20  # İstediğin gibi değiştir


def yukle():
    if os.path.exists(DOSYA):
        with open(DOSYA, encoding="utf-8") as f:
            return json.load(f)
    return {}


def kaydet(veri):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)


def hafta_baslangici(tarih):
    return tarih - timedelta(days=tarih.weekday())  # Pazartesi


def tarih_al(metin):
    if not metin.strip():
        return date.today()
    return datetime.strptime(metin.strip(), "%d.%m.%Y").date()


def soru_ekle(veri):
    try:
        tarih = tarih_al(input("Tarih (GG.AA.YYYY, boş = bugün): "))
        sayi = int(input("Çözülen soru sayısı: "))
    except ValueError:
        print("Hatalı giriş, tekrar dene.")
        return
    anahtar = tarih.isoformat()
    veri[anahtar] = veri.get(anahtar, 0) + sayi
    kaydet(veri)
    print(f"{tarih.strftime('%d.%m.%Y')} için toplam: {veri[anahtar]} soru")


def ilerleme_cubugu(oran, uzunluk=20):
    dolu = int(min(oran, 1) * uzunluk)
    return "█" * dolu + "░" * (uzunluk - dolu)


def haftalik_rapor(veri):
    if not veri:
        print("Henüz kayıt yok.")
        return
    haftalar = {}
    for t, sayi in veri.items():
        baslangic = hafta_baslangici(date.fromisoformat(t))
        haftalar[baslangic] = haftalar.get(baslangic, 0) + sayi

    print(f"\n{'Hafta':<25}{'Çözülen':>8}{'Hedef':>7}{'Kalan':>7}  İlerleme")
    print("-" * 70)
    toplam = 0
    for baslangic in sorted(haftalar):
        bitis = baslangic + timedelta(days=6)
        cozulen = haftalar[baslangic]
        toplam += cozulen
        kalan = max(HAFTALIK_HEDEF - cozulen, 0)
        oran = cozulen / HAFTALIK_HEDEF
        aralik = f"{baslangic.strftime('%d.%m')} - {bitis.strftime('%d.%m.%Y')}"
        print(f"{aralik:<25}{cozulen:>8}{HAFTALIK_HEDEF:>7}{kalan:>7}  "
              f"{ilerleme_cubugu(oran)} {oran:.0%}")
    print("-" * 70)
    print(f"Toplam çözülen soru: {toplam}\n")


def gunluk_liste(veri):
    for t in sorted(veri):
        d = date.fromisoformat(t)
        print(f"{d.strftime('%d.%m.%Y')}: {veri[t]} soru")


def main():
    veri = yukle()
    while True:
        print("\n1) Soru ekle\n2) Haftalık rapor\n3) Günlük liste\n4) Çıkış")
        secim = input("Seçim: ").strip()
        if secim == "1":
            soru_ekle(veri)
        elif secim == "2":
            haftalik_rapor(veri)
        elif secim == "3":
            gunluk_liste(veri)
        elif secim == "4":
            break
        else:
            print("Geçersiz seçim.")


if __name__ == "__main__":
