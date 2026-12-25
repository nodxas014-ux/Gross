# AQSh logistikasi uchun ingliz tili (B1)

Dispatcher, updater va recruiter’lar uchun inglizcha–o‘zbekcha o‘quv materiallari: iboralar, jonli dialoglar, lug‘at, audio mashqlar, qo‘llanma modullari va telefonda ishlaydigan o‘quv ilovasi.

**Sayt:** https://gross-indol.vercel.app — `main` branch’ga har bir push Vercel’da avtomatik deploy bo‘ladi.

## 📑 Mundarija

### Kurs 1 — Check Call English (`/`)

| Fayl | Mavzu | Hajmi |
|---|---|---|
| `01_Updater_Toliq_Iboralar.md` | Updater: check call, detention, lumper, POD/OS&D, tracking | 111 ibora |
| `02_Dispatcher_Toliq_Iboralar.md` | Dispatcher: broker, narx savdolashish, TONU, RateCon | 112 ibora |
| `03_Recruiter_Toliq_Iboralar.md` | Recruiter: cold call, hujjatlar, to‘lov, e’tirozlar | 107 ibora |
| `04_Ish_Boshlash_Uchun_Jonli_Suhbatlar.md` | Asosiy dialoglar | Dialog 1–7 |
| `05_Logistika_Slang_Va_Qisqartmalar_Lugati.md` | Lug‘at | 100 atama |
| `06_Qiyin_Vaziyatlar_Dialoglari.md` | Broker bosim o‘tkazganda | Dialog 8–12 |
| `09_Broker_Va_Driver_Kundalik_Dialoglar.md` | Narxni yopish, haydovchini ko‘ndirish | Dialog 24–25 |

### Kurs 2 — Relay Ready English (`Amazon_Relay/`)

| Fayl | Mavzu | Hajmi |
|---|---|---|
| `01_Relay_Dispatch_Iboralar.md` | Relay Load Board, band qilish, power-only, scorecard | 82 ibora |
| `02_Gate_va_Yard_Iboralar.md` | Darvoza, yard, plomba, xavfsizlik | 84 ibora |
| `03_Relay_Support_Iboralar.md` | Relay Support: kechikish, bekor qilish, dispute | 82 ibora |
| `04_Amazon_Jonli_Suhbatlar.md` | Asosiy dialoglar | Dialog 1–5 |
| `05_Amazon_Relay_Lugati.md` | Lug‘at | 92 atama |
| `06_Amazon_Qiyin_Vaziyatlar.md` | Qiyin vaziyatlar | Dialog 6–10 |
| `07_ROC_Iboralar.md` | ROC (Relay Operations Center) | 72 ibora |
| `08_ROC_Dialoglari.md` | ROC bilan suhbatlar | Dialog 11–18 |
| `09_ROC_Kundalik_Dialoglar.md` | ROC bilan kundalik qo‘ng‘iroqlar (callback) | Dialog 24–33 |
| `10_ROC_Qoidalari.md` | ROC qoidalari: bobtail/cancel, delay report, buzuq treyler | Qo‘llanma |

### Ikkala kurs uchun umumiy modullar

| Fayl | Mavzu | Hajmi |
|---|---|---|
| `00_Fonetik_Alifbo.md` | NATO alifbosi: VRID, SCAC, email va ismlarni harfma-harf aytish | 55 ibora |
| `07_Vaqt_Mintaqalari.md` | AQSh soat mintaqalari, Arizona, split state’lar, DST, Toshkent bilan farq, Time Zone Trap | 13 ibora · Dialog 21 |
| `08_ELD_HOS_Qoidalari.md` | ELD statuslari, 11/14/70 soat, 30 daqiqa, 34 soat restart, split sleeper, trip planning, violation | 15 ibora · Dialog 22–23 |

O‘quv ilovasining **«Qo‘llanma»** bo‘limida umumiy modullar interaktiv vositalar bilan ishlaydi:
- **jonli soatlar** — Toshkent va AQShning 4 ta mintaqasi, Arizona eslatmasi;
- **appointment konvertori** — ombor vaqti Toshkentda va boshqa mintaqalarda nechchi;
- **shtat qidiruvi** — ikkiga bo‘lingan shtatlar uchun ogohlantirish bilan;
- **HOS & Trip Time Estimator** — yuk bitta smenada yetadimi yoki 10 soatlik dam kerakmi.

Hammasi tashqi kutubxonasiz, brauzerning `Intl.DateTimeFormat` API’si orqali ishlaydi va yozgi/qishki vaqtni avtomatik hisoblaydi.

## Fayl tuzilishi

Har bir kursda:
- iboralar jadvali (inglizcha | o‘zbekcha | qachon ishlatiladi) va dialoglar (har bir replika tagida tarjima);
- `audio_mashqlar/` — MP3 fayllar (Microsoft Edge neural TTS);
- `check-call.html` / `Amazon_Relay/relay-ready.html` — o‘quv ilovasi (sayt va oflayn foydalanish uchun); `audio_mashqlar/` papkasi yonida brauzerda oching;
- `Oquv_Ilovasi.html` — xuddi shu ilovaning Claude artifact formatidagi nusxasi.

## Audio va ilovani qayta yaratish

Python 3.12 kerak. Kutubxonalar (`edge-tts`, `miniaudio`, `markdown`) birinchi ishga tushirishda avtomatik o‘rnatiladi.

```bash
python generate_audio.py               # asosiy kurs
python build_app.py

python generate_audio.py Amazon_Relay  # Amazon kursi
python build_app.py Amazon_Relay
```

Har bir kursning fayllari, ovozlari, qo‘llanmalari va ilova matnlari o‘z papkasidagi `loyiha.json` da. Ilova shabloni — `ilova/shablon.html` (ikkala kurs uchun umumiy).

> Narxlar, summalar, VRID va facility code’lar — misol uchun. HOS qoidalari FMCSA’ning federal qoidalari asosida soddalashtirilgan; aniq qoidalar va istisnolarni [fmcsa.dot.gov](https://www.fmcsa.dot.gov/regulations/hours-of-service) dan tekshiring. Amazon Relay qoidalari o‘zgarib turadi: aniq shartlarni Relay’dagi carrier shartnomasidan tekshiring.
