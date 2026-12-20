## 1. Retry mexanizmi

API sorğularında müvəqqəti xətalar baş verdikdə retry mexanizmindən istifadə edilir.

- Maksimum cəhd sayı: 6
- Gecikmə: Eksponensial artım (2, 4, 8, 16, 30 saniyə və s.)
- Maksimum əsas gecikmə: 30 saniyə
- Əlavə təsadüfi gecikmə: 0–1 saniyə
- HTTP 429 və 503, həmçinin şəbəkə xətalarında retry tətbiq edilir.

**Rədd edilən alternativ:** Sonsuz retry seçilmədi, çünki prosesin uzun müddət davam etməsinə səbəb ola bilər.