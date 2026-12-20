# DECISIONS – Week 4

## 1. Retry mexanizmi
API sorğularında müvəqqəti xətalar baş verdikdə retry mexanizmindən istifadə edilir.

- Maksimum cəhd sayı: 3
- Gecikmə: 2 saniyə
- Məqsəd: Müvəqqəti API xətalarının qarşısını almaq.

**Rədd edilən alternativ:** Sonsuz retry seçilmədi, çünki pipeline-ın uzun müddət dayanmasına səbəb ola bilər.

## 2. İdempotentlik
Pipeline təkrar işə salındıqda eyni məlumatların bazada təkrar yaranmaması təmin edilir.

- Mövcud məlumatlar təmizlənərək yenidən yüklənir.
- Nəticədə dublikat məlumatların yaranmasının qarşısı alınır.

**Rədd edilən alternativ:** Hər dəfə məlumatları əlavə etmək (INSERT) seçilmədi, çünki dublikatlar yarana bilər.

## 3. Partisiyalama
Parquet faylları tarixə görə təşkil edilir.

- Partisiyalama sütunu: date
- Fayl nümunəsi: 2026-11-03.parquet

**Rədd edilən alternativ:** Bütün məlumatları bir böyük faylda saxlamaq seçilmədi, çünki tarix üzrə məlumatları tapmaq çətinləşir.

## 4. Ümumi nəticə
Bu qərarlar API xətalarına davamlılığı, təkrar icra zamanı məlumatların düzgünlüyünü və məlumatların daha rahat idarə edilməsini təmin etmək məqsədilə seçilmişdir.