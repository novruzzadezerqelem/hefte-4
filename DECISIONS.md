# DECISIONS – Week 4

## 1. Retry
Müvəqqəti API xətalarında sorğuların yenidən göndərilməsi üçün retry mexanizmindən istifadə olunur.

## 2. İdempotentlik
Pipeline təkrar işə salındıqda dublikat məlumatların yaranmasının qarşısı alınır.

## 3. Partisiyalama
Parquet məlumatları tarixə görə təşkil edilir.

## 4. Rədd edilən alternativlər
Sonsuz retry seçilmədi, çünki prosesin uzun müddət davam etməsinə səbəb ola bilər.