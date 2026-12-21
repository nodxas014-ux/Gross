# AQSh logistikasi uchun ingliz tili (B1)

Dispatcher, updater va recruiter’lar uchun inglizcha–o‘zbekcha o‘quv materiallari: iboralar, jonli dialoglar, lug‘at, audio mashqlar va telefonda ishlaydigan o‘quv ilovasi.

**Sayt:** https://gross-indol.vercel.app — `main` branch’ga har bir push Vercel’da avtomatik deploy bo‘ladi.

## Loyihalar

| Papka | Mazmuni |
|---|---|
| `/` (asosiy) | **Check Call English** — Updater (111), Dispatcher (112), Recruiter (107), Fonetik alifbo (55) iboralari, 12 dialog (7 asosiy + 5 qiyin vaziyat), 100 atamali lug‘at |
| `Amazon_Relay/` | **Relay Ready English** — Relay Dispatch (82), Gate & Yard (84), Relay Support (82), ROC (72), Fonetik alifbo (55) iboralari, 18 dialog (5 asosiy + 5 qiyin vaziyat + 8 ROC), 92 atamali lug‘at |

`00_Fonetik_Alifbo.md` (NATO / Military alphabet) ikkala kurs uchun umumiy.

Har bir loyihada:
- `01`–`03` (Amazon’da `07` ham) — iboralar jadvali (inglizcha | o‘zbekcha | qachon ishlatiladi)
- `04`, `06` (Amazon’da `08` ham) — dialoglar (har bir replika tagida tarjima)
- `05` — lug‘at
- `audio_mashqlar/` — MP3 fayllar (Microsoft Edge neural TTS)
- `check-call.html` / `Amazon_Relay/relay-ready.html` — o‘quv ilovasi (sayt va oflayn foydalanish uchun); `audio_mashqlar/` papkasi yonida brauzerda oching
- `Oquv_Ilovasi.html` — xuddi shu ilovaning Claude artifact formatidagi nusxasi

## Audio va ilovani qayta yaratish

Python 3.12 kerak. Kutubxonalar (`edge-tts`, `miniaudio`) birinchi ishga tushirishda avtomatik o‘rnatiladi.

```bash
python generate_audio.py               # asosiy loyiha
python build_app.py

python generate_audio.py Amazon_Relay  # Amazon loyihasi
python build_app.py Amazon_Relay
```

Har bir loyihaning fayllari, ovozlari va ilova matnlari o‘z papkasidagi `loyiha.json` da. Ilova shabloni — `ilova/shablon.html` (ikkala loyiha uchun umumiy).

> Narxlar, summalar, VRID va facility code’lar — misol uchun. Amazon Relay qoidalari o‘zgarib turadi: aniq shartlarni Relay’dagi carrier shartnomasidan tekshiring.
