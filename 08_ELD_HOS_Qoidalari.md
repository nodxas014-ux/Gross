# ⏱️ ELD va HOS qoidalari (Hours of Service — 11 / 14 / 70 soatlik tizim)

> **Daraja:** B1 · **15 ta ibora + 2 ta dialog** · Ikkala kurs uchun umumiy modul.
> **Audio:** `audio_mashqlar/00_hos_audio.mp3`, `dialog_22.mp3`, `dialog_23.mp3`.
> 💻 O‘quv ilovasining **«Qo‘llanma»** bo‘limida bu modul bilan birga **HOS & Trip Time Estimator** kalkulyatori ishlaydi.

**Nega bu muhim?** Dispatcher yukni band qilishdan oldin haydovchining soatlari yetishini bilishi shart. HOS (Hours of Service) — FMCSA’ning haydovchi qancha ishlashi va qancha dam olishi kerakligi haqidagi qoidalari. ELD esa shu soatlarni avtomatik yozib boradi. Soat yetmaydigan yuk = kechikish, qoidabuzarlik (violation), jarima va CSA reytingining tushishi.

> ⚠️ Bu yerda **yuk tashuvchi (property-carrying) haydovchilar** uchun federal (FMCSA, 49 CFR Part 395) qoidalar sodda tilda tushuntirilgan. Istisnolar va o‘zgarishlarni [fmcsa.dot.gov](https://www.fmcsa.dot.gov/regulations/hours-of-service) saytidan tekshiring.

<div class="tool" data-tool="hos-estimator"></div>

---

## 1. ELD nima va u qanday ishlaydi?

**ELD (Electronic Logging Device)** — mashina dvigateliga ulangan elektron qurilma (Motive, Samsara va boshqalar). U haydovchining ish va dam olish vaqtini avtomatik yozadi va qog‘oz loglar o‘rnini bosadi. Mashina taxminan **5 mph** dan tez yura boshlasa, ELD haydovchini o‘zi **Driving** statusiga o‘tkazadi.

| Status | To‘liq nomi | Ma’nosi | Misollar |
|---|---|---|---|
| **OFF** | Off-Duty | Ishdan tashqari, dam olish vaqti | Uyda, mehmonxonada, ishsiz tanaffusda |
| **SB** | Sleeper Berth | Kabinadagi yotoq joyida dam olish/uxlash | Tungi uyqu, split sleeper dam olishi |
| **D** | Driving | Rulda, mashina harakatda | Yo‘lda haydash |
| **ON** | On-Duty Not Driving | Ishlayapti, lekin haydamayapti | Pre-trip inspection, yuklash/tushirish, zapravka, DOT tekshiruvi, hujjatlar |

**Qo‘shimcha maxsus holatlar:**
- **PC (Personal Conveyance)** — yuksiz, shaxsiy maqsadda qisqa yurish (masalan, mehmonxona yoki ovqatlanish joyiga). Haydash vaqtiga qo‘shilmaydi, lekin qoidalari qat’iy.
- **YM (Yard Move)** — hovli (yard) ichida treylerni ko‘chirish; On-Duty hisoblanadi.

> 🔴 ELD yozuvlarini soxtalashtirish (noto‘g‘ri status, "log’ni to‘g‘rilash") — jiddiy qoidabuzarlik. Dispatcher hech qachon haydovchidan buni so‘ramaydi.

## 2. Asosiy HOS qoidalari (yuk tashuvchilar uchun)

| Qoida | Nima deydi | Eslab qolish uchun |
|---|---|---|
| **11 soat** | 10 soat dam olgandan keyin ko‘pi bilan 11 soat haydash | Rulda — 11 |
| **14 soat** | Smena boshlangandan keyin 14 soat o‘tgach, haydash taqiqlanadi | Taymer to‘xtamaydi |
| **30 daqiqa** | Jami 8 soat haydagandan keyin kamida 30 daqiqa tanaffus | OFF, SB yoki ON — hammasi bo‘ladi |
| **10 soat** | Yangi smena uchun kamida 10 soat ketma-ket OFF/SB | 10 dam → 11/14 yangilanadi |
| **70 soat / 8 kun** | 8 kunda jami Driving + On-Duty 70 soatdan oshmasin | Haftalik limit |
| **34 soat restart** | Ketma-ket 34 soat dam — 70 soatlik tsikl nolga qaytadi | Hafta oxiri dam olish |
| **Split sleeper** | 10 soatni 7/3 yoki 8/2 qilib bo‘lish mumkin | 14 soatlik oynani "muzlatadi" |

### 2.1 11 soatlik haydash qoidasi (11-Hour Driving Limit)

Haydovchi **10 soat ketma-ket dam olgandan** keyin ko‘pi bilan **11 soat** rulda bo‘la oladi. 11 soat tugasa, yana 10 soat dam olmaguncha haydash mumkin emas.

### 2.2 14 soatlik smena oynasi (14-Hour Window)

Haydovchi ishni boshlagan paytdan (**ON** yoki **D** ga o‘tgan paytdan) boshlab **14 soatlik oyna** ochiladi.
- 🔴 **Bu taymer to‘xtamaydi:** tushlik, zapravka, omborda kutish — hammasi oynadan "yeydi".
- 14 soat tugagach, 11 soatlik haydash vaqti qolgan bo‘lsa ham, **rulga o‘tirish taqiqlanadi** (ON-duty ish qilish mumkin, haydash — yo‘q).
- **Misol:** haydovchi 05:00 da pre-trip qildi → oyna **19:00 da yopiladi**, u qancha haydagan bo‘lishidan qat’i nazar.

### 2.3 30 daqiqalik majburiy tanaffus (30-Minute Break)

Jami **8 soat haydagandan** keyin haydashni davom ettirish uchun kamida **30 daqiqa ketma-ket** haydamaslik kerak. Bu tanaffus **OFF**, **SB** yoki **ON-Duty** statusida bo‘lishi mumkin. Masalan, 30 daqiqadan uzoq davom etgan yuklash yoki zapravka ham tanaffus hisoblanadi.

### 2.4 10 soatlik dam olish (10-Hour Off-Duty)

Yangi 11/14 soatlik smena ochilishi uchun kamida **10 soat ketma-ket** **OFF** yoki **SB** (yoki ikkalasining aralashmasi) kerak.

### 2.5 70 soat / 8 kun tsikli va 34 soatlik restart

- Ketma-ket **8 kun** ichida jami **Driving + On-Duty** soatlar **70** dan oshmasligi kerak (har kuni ishlamaydigan kompaniyalar uchun — 60 soat / 7 kun).
- Bu "sirpanuvchi" (rolling) hisob: har yarim tunda 8 kun oldingi kunning soatlari qaytib keladi — buni **recap** deyishadi.
- Soatlar tugasa — ketma-ket **34 soat** dam olib (**34-Hour Restart**), tsiklni 70 soatga to‘liq qaytarish mumkin.

### 2.6 Split Sleeper Berth (7/3 va 8/2 qoidasi)

10 soatlik dam olishni ikkiga bo‘lish mumkin:
- bir qismi kamida **7 soat Sleeper Berth**’da, ikkinchisi kamida **2 soat** OFF yoki SB’da, jami kamida **10 soat** (masalan, **7+3** yoki **8+2**);
- ikkala qism ham **14 soatlik oynaga hisoblanmaydi** — ya’ni oynani vaqtincha "muzlatadi";
- shu sababli haydovchi kun bo‘yi uzoq kutganda (masalan, receiver tunda ochiladi) smenasini moslashuvchan reja qila oladi.

> 💡 Split sleeper hisob-kitobi chalkash. Rejalashtirishdan oldin haydovchining ELD’sidagi "available hours" ko‘rsatkichiga qarang yoki safety bo‘limidan so‘rang.

### 2.7 Boshqa istisnolar (qisqacha)

- **Adverse driving conditions** — kutilmagan og‘ir ob-havo yoki yo‘l sharoitida haydash va oynaga **+2 soat** qo‘shilishi mumkin.
- **Short-haul** — 150 havo mili radiusida ishlaydigan va har kuni bazaga qaytadigan haydovchilar uchun yengillashtirilgan qoidalar.
- Bu istisnolarni ishlatishdan oldin safety bo‘limi bilan maslahatlashing.

## 3. Dispatcher va updaterlar uchun Trip Planning

### 3.1 O‘rtacha tezlik qoidasi: 50–55 mph

Dispatcher hech qachon 65–70 mph bilan hisoblamaydi. Zapravka, tirbandlik, ob-havo, tog‘li yo‘llar va tanaffuslar hisobiga real rejalashtirishda **50–55 mph** olinadi.

| Masofa | 55 mph bilan | 50 mph bilan | Necha smena |
|---|---|---|---|
| 250 mil | ~4.5 soat | 5 soat | Yarim smena |
| 500 mil | ~9 soat | 10 soat | 1 smena |
| 550 mil | 10 soat | 11 soat | 1 smena (chegarada) |
| 700 mil | ~12.7 soat | 14 soat | 1 smena + 10 soat dam |
| 1,000 mil | ~18 soat | 20 soat | 2 smena |
| 1,500 mil | ~27 soat | 30 soat | 3 smena (yoki team) |

**Tez hisob:** solo haydovchi kuniga ~**500–550 mil**, team — ~**1,000 mil va undan ko‘p**.

### 3.2 Detention va 14 soatlik taymer xavfi

Haydovchi omborda 4–5 soat kutib qolsa, 14 soatlik oyna "yonib ketadi":
- **Misol:** 05:00 da smena boshlandi, 07:00 da shipperga keldi, 12:00 da yuklandi → oyna 19:00 da yopiladi, ya’ni faqat **7 soat** qoldi, holbuki haydash uchun 11 soat bor edi.
- Natija: yetkazishga ulgurmaydi → **brokerga darhol xabar bering**, yangi appointment so‘rang (*reschedule*) va **detention** talab qiling.
- Brokerga tushuntirish formulasi: *"He waited five hours at the shipper, and his 14-hour clock is still running. He can drive only until 7 PM, so he'll need his 10-hour break and deliver tomorrow at 10 AM."*

### 3.3 DOT violation (qoidabuzarlik) va oqibatlari

- **Out-of-Service (OOS):** inspeksiyada HOS buzilgani aniqlansa, haydovchi yo‘lda to‘xtatiladi va dam olishi tugamaguncha hayday olmaydi — yuk kechikadi.
- **Jarimalar:** haydovchi va kompaniyaga katta jarimalar solinishi mumkin.
- **CSA ballari:** buzilishlar **HOS Compliance** ko‘rsatkichiga tushadi — ko‘p buzilish = ko‘proq inspeksiya, qimmatroq sug‘urta, brokerlar va Amazon’ning ishonchi pasayadi.
- **ELD’ni soxtalashtirish** — eng og‘ir holatlardan biri. Dispatcherning ishi soatlar ichida reja tuzish, haydovchini qoidani buzishga undash emas.

> ✅ **Oltin qoida:** *"We don't run illegal."* — soat yetmasa, yuk emas, reja o‘zgaradi.

## 4. Inglizcha iboralar (B1)

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 1 | How many hours do you have left on your 11 and 14? | 11 va 14 soatingizdan qanchasi qoldi? | Yuk band qilishdan oldin. |
| 2 | How many hours do you have left on your 70? | 70 soatlik tsiklingizda qancha soat qoldi? | Haftalik limitni tekshirish. |
| 3 | What time did you start your shift today? | Bugun smenangizni soat nechada boshladingiz? | 14 soatlik oynani hisoblash. |
| 4 | Did you take your 30-minute break yet? | 30 daqiqalik tanaffusingizni qildingizmi? | 8 soatlik haydash oldidan. |
| 5 | He ran out of hours, so he needs his 10-hour break. | Uning soatlari tugadi, shuning uchun 10 soatlik dam olishi kerak. | Ko‘pchilik buni "10-hour reset" ham deydi. |
| 6 | Can you make the delivery before your 14-hour clock expires? | 14 soatlik taymeringiz tugashidan oldin yetkaza olasizmi? | Reja tekshirish. |
| 7 | He's on his 34-hour restart until Monday morning. | U dushanba ertalabgacha 34 soatlik restartda. | Haftalik dam. |
| 8 | He's in the sleeper berth right now. | U hozir yotoq joyida (sleeper berth) dam olyapti. | Qo‘ng‘iroq qilmaslik uchun. |
| 9 | The loading time counts as your 30-minute break. | Yuklash vaqti 30 daqiqalik tanaffusingiz hisoblanadi. | On-duty ham tanaffus bo‘la oladi. |
| 10 | He has been waiting at the shipper for five hours, and his 14-hour clock is still running. | U shipperda besh soatdan beri kutyapti, 14 soatlik taymeri esa to‘xtamay ketyapti. | Brokerga detention haqida. |
| 11 | If they don't load him soon, he will be out of hours. | Agar uni tezda yuklashmasa, soatlari tugab qoladi. | Ogohlantirish. |
| 12 | We need to reschedule the delivery for tomorrow morning. | Yetkazishni ertangi ertalabga ko‘chirishimiz kerak. | Appointment o‘zgartirish. |
| 13 | He can split his break: seven hours in the sleeper and three hours off duty. | U dam olishini bo‘lishi mumkin: yetti soat sleeper’da va uch soat off-duty. | Split sleeper. |
| 14 | We plan at 50 to 55 miles an hour, so 550 miles is one full day. | Biz soatiga 50–55 mil bilan rejalashtiramiz, shuning uchun 550 mil — bitta to‘liq kun. | Brokerga ETA tushuntirish. |
| 15 | We don't run illegal. He will not drive over his hours. | Biz qoidani buzib ishlamaymiz. U soatlaridan oshib haydamaydi. | Bosimga javob. |

## Dialog 22 — Dispatcher ↔ Driver: Soatlar yangi yukka yetadimi?

🎧 **Audio:** `audio_mashqlar/dialog_22.mp3` · 🗣 **Ovozlar:** Dispatcher (siz) — Andrew · Driver — Christopher

**Vaziyat:** Soat 11:00. Siz yangi yukni band qilmoqchisiz: pickup 110 mil narida (13:30, live load), so‘ng Atlantaga 480 mil, delivery ertaga 07:00 da. Avval Bek’ning soatlarini tekshirasiz.

**Dispatcher:** Hey, Bek. Quick question before I book a load. How many hours do you have left on your 11 and 14?
> Salom, Bek. Yuk band qilishdan oldin qisqa savol. 11 va 14 soatingizdan qanchasi qoldi?

**Driver:** I started at 6 this morning, and I've driven about 5 hours. So I have 6 hours of driving left, and my 14 ends at 8 PM.
> Bugun ertalab 6 da boshladim, taxminan 5 soat haydadim. Demak, 6 soat haydash vaqtim qoldi, 14 soatligim esa 20:00 da tugaydi.

**Dispatcher:** Did you take your 30-minute break yet?
> 30 daqiqalik tanaffusingizni qildingizmi?

**Driver:** Not yet. I'll need it in about 3 hours.
> Hali yo‘q. Taxminan 3 soatdan keyin kerak bo‘ladi.

**Dispatcher:** Okay. The pickup is 110 miles from you, with a 1:30 appointment. It's a live load, about an hour and a half.
> Xo‘p. Pickup sizdan 110 mil narida, appointment 13:30 da. Live load, taxminan bir yarim soat.

**Driver:** I can be there by 1 PM. And the loading time will count as my 30-minute break.
> 13:00 gacha yetib boraman. Yuklash vaqti esa 30 daqiqalik tanaffusim hisoblanadi.

**Dispatcher:** Right. After loading, it's 480 miles to Atlanta, and the delivery is tomorrow at 7 AM.
> To‘g‘ri. Yuklangandan keyin Atlantagacha 480 mil, delivery ertaga soat 7:00 da.

**Driver:** Hmm. If they load me by 3, I'll have about 4 hours of driving left today.
> Hmm. Agar 15:00 gacha yuklashsa, bugun taxminan 4 soat haydash vaqtim qoladi.

**Dispatcher:** So you can drive about 220 miles, and then you need your 10-hour break.
> Demak, taxminan 220 mil hayday olasiz, keyin 10 soatlik dam olishingiz kerak.

**Driver:** Yes. I'd stop around 7 PM and start again at 5 in the morning.
> Ha. Taxminan 19:00 da to‘xtab, ertalab 5:00 da yana yo‘lga chiqaman.

**Dispatcher:** Then you still have 260 miles. That's almost 5 hours, so you'd arrive around 10 AM. That's late for a 7 AM appointment.
> Unda yana 260 mil qoladi. Bu deyarli 5 soat, ya’ni taxminan 10:00 da yetib borasiz. Bu 7:00 dagi appointment uchun kech.

**Driver:** Yeah. I can't make 7 AM legally.
> Ha. 7:00 ga qonuniy yo‘l bilan ulgura olmayman.

**Dispatcher:** Thanks for the numbers. I won't book it with a 7 AM delivery. I'll ask the broker for 11 AM. If they say no, I'll find another load.
> Raqamlar uchun rahmat. Uni 7:00 dagi delivery bilan band qilmayman. Brokerdan 11:00 ni so‘rayman. Rozi bo‘lmasa, boshqa yuk topaman.

**Driver:** Sounds good. I don't want to run out of hours on the road.
> Yaxshi. Yo‘lda soatim tugab qolishini xohlamayman.

**Dispatcher:** Of course. Safety first. I'll call you back in 15 minutes.
> Albatta. Xavfsizlik birinchi o‘rinda. 15 daqiqada qayta qo‘ng‘iroq qilaman.

### 🔑 Eslab qoling
- *How many hours do you have left on your 11 and 14?*
- *The loading time will count as my 30-minute break.* — on-duty ham tanaffus.
- *I can't make 7 AM legally.* — 🎧 haydovchi javobi.
- *I won't book it with a 7 AM delivery.* — soat yetmasa, reja o‘zgaradi.

## Dialog 23 — Dispatcher ↔ Broker: Detention sabab 14 soat tugadi, delivery’ni ko‘chirish

🎧 **Audio:** `audio_mashqlar/dialog_23.mp3` · 🗣 **Ovozlar:** Dispatcher (siz) — Andrew · Broker — Emma

**Vaziyat:** Bek 05:00 da smenani boshladi, 06:00 dagi appointmentga shipperga vaqtida keldi, lekin uni faqat 13:00 da yukladilar (7 soat kutish). 14 soatlik oyna 19:00 da yopiladi. Delivery ertaga 06:00 da, 600 mil narida. Siz brokerga vaziyatni tushuntirib, yangi vaqt va detention so‘raysiz.

**Dispatcher:** Hi, Karen. This is Alex from Silk Road Trucking, about load 55017. I need to talk to you about the delivery appointment.
> Salom, Karen. Men Silk Road Trucking’dan Alex, 55017-raqamli yuk bo‘yicha. Delivery appointmenti haqida gaplashishim kerak.

**Broker:** Hi, Alex. Is the driver loaded?
> Salom, Alex. Haydovchi yuklandimi?

**Dispatcher:** He just got loaded, but there's a problem. He arrived at 6 AM for his appointment, and they didn't load him until 1 PM. He waited seven hours.
> Hozirgina yuklandi, lekin muammo bor. U appointmenti uchun 6:00 da kelgan, lekin uni 13:00 gacha yuklashmadi. U yetti soat kutdi.

**Broker:** Wow, that's a long wait. But he can still make the 6 AM delivery tomorrow, right?
> Voy, uzoq kutibdi. Lekin u ertangi 6:00 dagi delivery’ga baribir ulguradi, to‘g‘rimi?

**Dispatcher:** Unfortunately, no. He started his shift at 5 AM, so his 14-hour clock ends at 7 PM. He can only drive about 300 miles today.
> Afsuski, yo‘q. U smenasini 5:00 da boshlagan, shuning uchun 14 soatlik taymeri 19:00 da tugaydi. U bugun faqat taxminan 300 mil hayday oladi.

**Broker:** Can't he drive through the night?
> Tun bo‘yi haydab bora olmaydimi?

**Dispatcher:** No, he can't. After 7 PM, he has to take his 10-hour break. That's the law, and we don't run illegal.
> Yo‘q, bo‘lmaydi. 19:00 dan keyin u 10 soatlik dam olishi shart. Bu qonun, biz esa qoidani buzib ishlamaymiz.

**Broker:** Okay, I understand. So what's his ETA?
> Xo‘p, tushunaman. Unda ETA’si qanday?

**Dispatcher:** He'll start again at 5 AM, with 300 miles to go. That's about six hours, so he can deliver around 11 AM.
> U 5:00 da yana yo‘lga chiqadi, 300 mil qoladi. Bu taxminan olti soat, demak 11:00 atrofida yetkaza oladi.

**Broker:** Let me call the receiver. ... Okay, they can take him at noon.
> Receiverga qo‘ng‘iroq qilay. ... Xo‘p, uni tushda, 12:00 da qabul qila olishadi.

**Dispatcher:** Noon works. Please send me a revised rate con with the new appointment.
> 12:00 to‘g‘ri keladi. Iltimos, yangi appointment bilan yangilangan rate con yuboring.

**Broker:** Will do.
> Albatta.

**Dispatcher:** Also, we need detention for the shipper. He waited seven hours. After two free hours, that's five hours.
> Yana shipperdagi kutish uchun detention kerak. U yetti soat kutdi. Ikki bepul soatdan keyin — besh soat.

**Broker:** Our detention is $40 an hour, so that's $200. Send me the BOL with the in and out times.
> Bizda detention soatiga $40, demak $200. Kirish va chiqish vaqtlari yozilgan BOL’ni yuboring.

**Dispatcher:** I'll send it right now. Thank you for understanding, Karen.
> Hoziroq yuboraman. Tushunganingiz uchun rahmat, Karen.

**Broker:** Thanks for telling me early, Alex.
> Erta xabar berganingiz uchun rahmat, Alex.

### 🔑 Eslab qoling
- *He waited seven hours, and his 14-hour clock ends at 7 PM.*
- *After 7 PM, he has to take his 10-hour break. That's the law.*
- *He can deliver around 11 AM.* — har doim aniq yangi ETA bering.
- *We need detention for the shipper.* — yo‘qotilgan vaqt uchun pul.
