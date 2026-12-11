# Haftalık Soru Takip Programı

Programlamaya Giriş dersi (Sakarya Üniversitesi) dönem projesi.

**Hazırlayan:** Hayrunnisa Demirtaş – b254400022

## Projenin Amacı

Günlük çözdüğüm soru sayısını kaydeden ve haftalık olarak raporlayan, Python ile yazılmış bir komut satırı programıdır. Her hafta için çözülen soru, hedef, kalan soru ve ilerleme yüzdesi gösterilir.

## Özellikler

- Tarih vererek (veya boş bırakıp bugünü seçerek) çözülen soru sayısını ekleme
- Aynı güne tekrar eklenen sorular otomatik toplanır
- Haftalık rapor: çözülen, hedef, kalan ve ilerleme çubuğu
- Günlük kayıtları listeleme
- Veriler `soru_takip.json` dosyasında saklanır

## Nasıl Çalıştırılır?

Python 3 yüklü olmalıdır. Ek kütüphane gerekmez.

```bash
python soru_takip.py
```

Menü: 1) Soru ekle 2) Haftalık rapor 3) Günlük liste 4) Çıkış

Tarih formatı `GG.AA.YYYY` şeklindedir (örnek: `15.12.2026`).

## Ayarlar

Haftalık hedef, `soru_takip.py` dosyasının başındaki `HAFTALIK_HEDEF` değişkeniyle değiştirilir.

## Yapay Zeka Kullanımı

Bu projede **Claude** (Anthropic) kullanıldı.

- **Fikir aşaması:** Ödev şartları Claude'a verildi ve haftalık soru takibi fikri birlikte netleştirildi.
- **Kodlama:** Programın ilk hali Claude ile yazıldı.
- **Test:** Örnek girdilerle çalıştırılarak haftalık hesabın doğru çalıştığı kontrol edildi.
- **Anlama:** Kodun her fonksiyonu Claude'dan açıklama istenerek öğrenildi.
