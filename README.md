# AutoFlow Engine V2.0

Ismatullayev Kamronbek uchun sun’iy intellekt yordamida tayyorlangan o‘quv loyihasi.

## Loyiha haqida

JSON sozlamalari asosida matnni avtomatik qayta ishlash, almashtirish va takroriy satrlarni olib tashlash.

## Ishga tushirish

Python 3.10+.

```bash
python flow_v2.py workflow.example.json input.txt output.txt
```

## Foydalanish
Avval input.txt yarating. Chiqish fayli yangi bo‘lishi kerak.

## Fayllar tuzilishi
flow_config.py — sozlamalar; flow_steps.py — amallar; flow_engine.py — bajarish; flow_report.py — natija; flow_v2.py — terminal dasturi.

## Sinov
```bash
python -m unittest discover -v
```

Avvalgi versiya fayllari saqlangan.
