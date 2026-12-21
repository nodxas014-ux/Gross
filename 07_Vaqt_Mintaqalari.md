# 🕐 AQSh soat mintaqalari (US Time Zones) va logistikada vaqt bilan ishlash

> **Daraja:** B1 · **13 ta ibora + 1 ta dialog** · Ikkala kurs uchun umumiy modul.
> **Audio:** `audio_mashqlar/00_timezones_audio.mp3` va `dialog_21.mp3`.
> 💻 O‘quv ilovasining **«Qo‘llanma»** bo‘limida bu modul bilan birga **jonli soatlar**, **interaktiv AQSh xaritasi** (soat mintaqalari, logistika hududlari, Pickup → Delivery vaqt farqi), **appointment konvertori** va **shtat qidiruvi** ishlaydi.

**Nega bu muhim?** AQShda materikning o‘zida 4 ta soat mintaqasi bor, ustiga yozgi vaqt (DST) ham qo‘shiladi. Dispatcher Toshkentda o‘tirib, Central’dagi shipper va Eastern’dagi receiver o‘rtasida yuk rejalashtiradi. Bitta noto‘g‘ri hisoblangan soat — kechikkan appointment, kuygan reyting yoki jarima demak. Bu modulda mintaqalarni, istisnolarni va eng ko‘p uchraydigan xatolarni o‘rganamiz.

<div class="tool" data-tool="tz-clock"></div>

<div class="tool" data-tool="us-map"></div>

<div class="tool" data-tool="tz-convert"></div>

<div class="tool" data-tool="tz-lookup"></div>

---

## 1. To‘rtta asosiy mintaqa (g‘arbdan sharqqa)

| Mintaqa | Qishda | Yozda (DST) | EST’ga nisbatan | Toshkentdan farq (qish / yoz) | Asosiy shtatlar |
|---|---|---|---|---|---|
| **Pacific** | PST (UTC−8) | PDT (UTC−7) | −3 soat | −13 / −12 soat | CA, WA, OR, NV |
| **Mountain** | MST (UTC−7) | MDT (UTC−6) | −2 soat | −12 / −11 soat | CO, UT, NM, MT, WY, ID, AZ* |
| **Central** | CST (UTC−6) | CDT (UTC−5) | −1 soat | −11 / −10 soat | TX, IL, MN, MO, LA, AL, WI, OK, AR, IA |
| **Eastern** | EST (UTC−5) | EDT (UTC−4) | 0 (tayanch) | −10 / −9 soat | NY, FL, GA, OH, PA, NC, MI, VA, NJ |

\* Arizona yozgi vaqtga o‘tmaydi — 3-bo‘limga qarang.

**Eslab qolish oson:** sharqqa yurgan sari soat **oldinga** (+1), g‘arbga yurgan sari **orqaga** (−1) suriladi. Eastern 12:00 bo‘lsa: Central 11:00, Mountain 10:00, Pacific 09:00.

## 2. Materikdagi 48 ta shtat (Lower 48) — to‘liq ro‘yxat

| Shtat | Kod | Mintaqa | Izoh |
|---|---|---|---|
| Alabama | AL | Central | — |
| Arizona | AZ | Mountain* | ⭐ Yozgi vaqtga o‘tmaydi (Navajo Nation’dan tashqari) |
| Arkansas | AR | Central | — |
| California | CA | Pacific | — |
| Colorado | CO | Mountain | — |
| Connecticut | CT | Eastern | — |
| Delaware | DE | Eastern | — |
| Florida | FL | Eastern / Central | ⚠️ Ikkiga bo‘lingan: Panhandle’ning g‘arbi — Central |
| Georgia | GA | Eastern | — |
| Idaho | ID | Mountain / Pacific | ⚠️ Ikkiga bo‘lingan: shimoliy panhandle — Pacific |
| Illinois | IL | Central | — |
| Indiana | IN | Eastern / Central | ⚠️ Ikkiga bo‘lingan: Gary va Evansville atrofi — Central |
| Iowa | IA | Central | — |
| Kansas | KS | Central / Mountain | ⚠️ Ikkiga bo‘lingan: g‘arbiy 4 okrug — Mountain |
| Kentucky | KY | Eastern / Central | ⚠️ Ikkiga bo‘lingan: g‘arbiy yarmi — Central |
| Louisiana | LA | Central | — |
| Maine | ME | Eastern | — |
| Maryland | MD | Eastern | — |
| Massachusetts | MA | Eastern | — |
| Michigan | MI | Eastern / Central | ⚠️ Ikkiga bo‘lingan: Wisconsin chegarasidagi 4 okrug — Central |
| Minnesota | MN | Central | — |
| Mississippi | MS | Central | — |
| Missouri | MO | Central | — |
| Montana | MT | Mountain | — |
| Nebraska | NE | Central / Mountain | ⚠️ Ikkiga bo‘lingan: g‘arbiy qismi — Mountain |
| Nevada | NV | Pacific | West Wendover shahri — Mountain |
| New Hampshire | NH | Eastern | — |
| New Jersey | NJ | Eastern | — |
| New Mexico | NM | Mountain | — |
| New York | NY | Eastern | — |
| North Carolina | NC | Eastern | — |
| North Dakota | ND | Central / Mountain | ⚠️ Ikkiga bo‘lingan: janubi-g‘arbi — Mountain |
| Ohio | OH | Eastern | — |
| Oklahoma | OK | Central | — |
| Oregon | OR | Pacific / Mountain | ⚠️ Ikkiga bo‘lingan: Malheur okrugi — Mountain |
| Pennsylvania | PA | Eastern | — |
| Rhode Island | RI | Eastern | — |
| South Carolina | SC | Eastern | — |
| South Dakota | SD | Central / Mountain | ⚠️ Ikkiga bo‘lingan: g‘arbiy yarmi — Mountain |
| Tennessee | TN | Central / Eastern | ⚠️ Ikkiga bo‘lingan: sharqiy qismi — Eastern |
| Texas | TX | Central / Mountain | ⚠️ Ikkiga bo‘lingan: El Paso va Hudspeth — Mountain |
| Utah | UT | Mountain | — |
| Vermont | VT | Eastern | — |
| Virginia | VA | Eastern | — |
| Washington | WA | Pacific | — |
| West Virginia | WV | Eastern | — |
| Wisconsin | WI | Central | — |
| Wyoming | WY | Mountain | — |

**Materikdan tashqari:** Alaska (AK) — Alaska Time (Aleut orollari — Hawaii-Aleutian); Hawaii (HI) — Hawaii Time, yozgi vaqtga o‘tmaydi. Washington, D.C. — Eastern.

**Logistika hududlari.** Brokerlar va recruiterlar ko‘pincha shtatlarni hududlar bo‘yicha aytadi: *"We run Midwest and Southeast"*. Bu rasmiy bo‘linish emas, lekin keng tarqalgan:

| Hudud | Shtatlar |
|---|---|
| **West Coast** | CA, OR, WA |
| **Mountain West** | NV, ID, MT, WY, UT, CO |
| **Southwest / South Central** | AZ, NM, TX, OK, AR, LA |
| **Midwest** | ND, SD, NE, KS, MN, IA, MO, WI, IL, IN, MI, OH |
| **Southeast** | KY, TN, MS, AL, GA, FL, SC, NC, VA, WV |
| **Northeast / Mid-Atlantic** | PA, NY, NJ, DE, MD, DC, CT, RI, MA, VT, NH, ME |

> 🗺️ Ilovadagi xarita okruglar (county) darajasida bo‘yalgan: har bir okrug markazi qaysi mintaqaga tushishiga qarab. Shuning uchun ikkiga bo‘lingan shtatlarning chegarasi ham ko‘rinadi. Chegarada joylashgan ayrim okruglarning bir qismi boshqa mintaqada bo‘lishi mumkin — aniq manzilni har doim tekshiring.
>
> 🔎 Xaritadagi qidiruvda ~1 900 ta AQSh shahri bor (aholisi 25 000+, GeoNames). Shahar uning koordinatasi bo‘yicha aniq mintaqani ko‘rsatadi — masalan, *El Paso, TX* → Mountain, *Pensacola, FL* → Central. Pickup va delivery’ni shahar bo‘yicha tanlasangiz, vaqt farqi aniq hisoblanadi.

## 3. Muhim istisnolar

### ⭐ Arizona (AZ) qoidasi

Arizona **yozgi vaqtga (DST) o‘tmaydi** va yil bo‘yi **MST (UTC−7)** da qoladi:
- **Qishda** (noyabr–mart) — Mountain bilan bir xil (Denver bilan bir xil vaqt).
- **Yozda** (mart–noyabr) — **Pacific bilan bir xil** (Los Angeles bilan bir xil vaqt), Denver’dan esa 1 soat orqada.
- **Istisno:** shimoli-sharqdagi **Navajo Nation** hududi DST’ga o‘tadi (uning ichidagi Hopi hududi esa o‘tmaydi).

> 💡 Yozda Phoenix’dan Los Angeles’ga yuk — soat farqi **0**. Phoenix’dan Denver’ga — **+1 soat**. Ko‘p dispatcherlar shu yerda adashadi.

### ⚠️ Ikkiga bo‘lingan shtatlar (Split States)

| Shtat | Asosiy qismi | Boshqa qismi | Qaysi hudud (misollar) |
|---|---|---|---|
| **Florida (FL)** | Eastern — Miami, Orlando, Jacksonville, Tallahassee | Central | Panhandle, Apalachicola daryosidan g‘arbda: Pensacola, Panama City |
| **Idaho (ID)** | Mountain — Boise, Idaho Falls | Pacific | Shimoliy panhandle: Coeur d’Alene, Lewiston |
| **Indiana (IN)** | Eastern — Indianapolis, Fort Wayne | Central | Shimoli-g‘arb (Chicago yaqini: Gary) va janubi-g‘arb (Evansville) |
| **Kansas (KS)** | Central — Wichita, Kansas City | Mountain | G‘arbiy chegaradagi 4 okrug: Sherman (Goodland), Wallace, Greeley, Hamilton |
| **Kentucky (KY)** | Eastern — Louisville, Lexington | Central | G‘arbiy yarmi: Bowling Green, Paducah |
| **Michigan (MI)** | Eastern — Detroit, Grand Rapids | Central | Wisconsin chegarasidagi 4 okrug: Gogebic, Iron, Dickinson (Iron Mountain), Menominee |
| **Nebraska (NE)** | Central — Omaha, Lincoln, North Platte | Mountain | G‘arbiy qismi: Scottsbluff, Ogallala, Sidney |
| **North Dakota (ND)** | Central — Fargo, Bismarck | Mountain | Janubi-g‘arbiy qismi: Dickinson, Bowman |
| **Oregon (OR)** | Pacific — Portland, Eugene | Mountain | Malheur okrugining katta qismi: Ontario |
| **South Dakota (SD)** | Central — Sioux Falls, Pierre | Mountain | G‘arbiy yarmi: Rapid City |
| **Tennessee (TN)** | Central — Nashville, Memphis | Eastern | Sharqiy qismi: Knoxville, Chattanooga |
| **Texas (TX)** | Central — Dallas, Houston, San Antonio | Mountain | G‘arbiy uchi: El Paso, Hudspeth okrugi |

> 🔴 **Qoida:** pickup va delivery vaqtini **shtatga qarab emas, aniq shahar yoki ZIP-kod bo‘yicha** tekshiring. Rate con’da vaqt mintaqasi yozilmagan bo‘lsa — brokerdan so‘rang. Tez tekshirish: ilovadagi shtat qidiruvi yoki internetda *"time in Pensacola FL"*.

## 4. Yozgi vaqt (Daylight Saving Time — DST)

| Nima bo‘ladi | Qachon | Soat |
|---|---|---|
| Yozgi vaqt boshlanadi | **Martning 2-yakshanbasi**, tungi 2:00 | 1 soat **oldinga** (EST → EDT) |
| Qishki vaqtga qaytiladi | **Noyabrning 1-yakshanbasi**, tungi 2:00 | 1 soat **orqaga** (EDT → EST) |
| 2027-yilda | 14-mart va 7-noyabr | — |

- **O‘zbekiston yozgi vaqtga o‘tmaydi** (UZT = UTC+5 yil bo‘yi). Shuning uchun Eastern bilan farq qishda **10 soat**, yozda **9 soat** bo‘ladi.
- Arizona (Navajo’dan tashqari) va Hawaii ham DST’ga o‘tmaydi.
- DST o‘zgaradigan tunda yo‘lda bo‘lgan haydovchining ETA’sini qayta hisoblang.

## 5. Dispatcher va updaterlar uchun oltin qoidalar

### 5.1 Local time (mahalliy vaqt) qoidasi

Brokerlarning rate con’larida va Amazon Relay kabi platformalarda appointment vaqti odatda **o‘sha bino (facility) joylashgan joyning mahalliy vaqtida** ko‘rsatiladi. Ya’ni Atlanta’dagi receiver uchun *"8:00 AM"* — bu **Eastern** vaqti, haydovchining telefonidagi yoki sizning vaqtingiz emas.

- Har doim vaqt yonidagi mintaqa belgisini qidiring: *EST, CST, CT, local*.
- Belgi yo‘q bo‘lsa, so‘rang: *"Is that in local time?"*
- Haydovchiga vaqtni aytganda **mintaqasi bilan** ayting: *"Your appointment is 8 AM Eastern."*

### 5.2 O‘zbekiston vaqti (UZT) bilan farq

**Toshkentda soat nechchi bo‘lsa, AQShda nechchi?** (qish / yoz)

| Toshkent (UZT) | Eastern | Central | Mountain | Pacific |
|---|---|---|---|---|
| 09:00 | 23:00 / 00:00 (kecha) | 22:00 / 23:00 (kecha) | 21:00 / 22:00 (kecha) | 20:00 / 21:00 (kecha) |
| 13:00 | 03:00 / 04:00 | 02:00 / 03:00 | 01:00 / 02:00 | 00:00 / 01:00 |
| 18:00 | 08:00 / 09:00 | 07:00 / 08:00 | 06:00 / 07:00 | 05:00 / 06:00 |
| 21:00 | 11:00 / 12:00 | 10:00 / 11:00 | 09:00 / 10:00 | 08:00 / 09:00 |
| 01:00 | 15:00 / 16:00 (kecha) | 14:00 / 15:00 (kecha) | 13:00 / 14:00 (kecha) | 12:00 / 13:00 (kecha) |

*"(kecha)" — AQShda hali oldingi kun. Masalan, qishda Toshkent dushanba 09:00 bo‘lsa, New York’da hali yakshanba 23:00.*

**Smena uchun amaliy xulosa:**
- Broker ofislari Eastern bo‘yicha taxminan **08:00–17:00** ishlaydi — bu Toshkentda qishda **18:00–03:00**, yozda **17:00–02:00**.
- Ko‘p omborlar tunda va erta tongda yuklaydi — tungi smenadagi updater uchun Toshkent kunduzi ham "ish vaqti".
- ROC va Relay Support 24/7 ishlaydi, lekin broker bilan kelishuvlarni ularning ish vaqtida qiling.

### 5.3 Vaqt mintaqasi tuzog‘i (Time Zone Trap)

**Misol:** Memphis (TN, **Central**) → Atlanta (GA, **Eastern**), ~390 mil. 55 mph bilan ~7 soat yo‘l. Appointment — **08:00 Eastern**.

| Reja | Jo‘nash (Central) | Yetib borish (Central) | Yetib borish (Eastern) | Natija |
|---|---|---|---|---|
| ❌ Xato hisob | 01:00 | 08:00 | **09:00** | 1 soat kechikdi |
| ✅ To‘g‘ri hisob | 00:00 yoki ertaroq | 07:00 | **08:00** | Vaqtida |

Haydovchi Central’dan Eastern’ga o‘tganda soati **1 soat oldinga suriladi** — u bir soatni "yo‘qotadi". G‘arbga yurganda esa aksincha, bir soat "yutadi".

> **Formula:** ETA (manzilning mahalliy vaqti) = jo‘nash vaqti + yo‘l vaqti + mintaqa farqi (sharqqa +1, g‘arbga −1).

### 5.4 Har bir yuk oldidan 5 qadamli tekshiruv

1. Pickup va delivery **qaysi shahar va ZIP**da? Mintaqani aniqlang (split state’larga alohida e’tibor).
2. Rate con’dagi vaqtlar **local time**mi? Ishonchingiz komil bo‘lmasa — so‘rang.
3. Yo‘lda **mintaqa chegarasi** bormi? ETA’ga ±1 soat qo‘shing.
4. **DST** o‘zgaradigan kunmi?
5. Haydovchiga vaqtni **mintaqasi bilan** ayting va updater uchun Toshkent vaqtini ham yozib qo‘ying.

## 6. Inglizcha iboralar (B1)

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 1 | Is that pickup time in Central or Eastern time? | Bu pickup vaqti Central bo‘yichami yoki Eastern bo‘yichami? | Rate con’da mintaqa yo‘q bo‘lsa. |
| 2 | Is the appointment in local time? | Appointment mahalliy vaqt bo‘yichami? | Har doim tasdiqlash. |
| 3 | What time zone is the receiver in? | Receiver qaysi vaqt mintaqasida? | Split state’larda ayniqsa. |
| 4 | The shipper is in Central time, and the receiver is in Eastern time. | Shipper Central vaqtida, receiver esa Eastern vaqtida. | Haydovchiga tushuntirish. |
| 5 | The driver is crossing into the Eastern time zone, so his ETA is 2 PM local time. | Haydovchi Eastern mintaqasiga o‘tyapti, shuning uchun uning ETA’si mahalliy vaqt bilan 14:00. | Brokerga ETA aytganda. |
| 6 | He will lose an hour when he crosses into Eastern time. | Eastern mintaqasiga o‘tganda u bir soat yo‘qotadi. | Sharqqa yurishda. |
| 7 | He will gain an hour when he goes west into Mountain time. | G‘arbga, Mountain mintaqasiga o‘tganda u bir soat yutadi. | G‘arbga yurishda. |
| 8 | Arizona doesn't change the clock, so in summer it's the same as Pacific time. | Arizona soatni o‘zgartirmaydi, shuning uchun yozda u Pacific vaqti bilan bir xil. | Arizona yuklarida. |
| 9 | Texas is mostly Central, but El Paso is on Mountain time. | Texas asosan Central’da, lekin El Paso Mountain vaqtida. | Split state misoli. |
| 10 | Let me check the ZIP code to confirm the time zone. | Vaqt mintaqasini tasdiqlash uchun ZIP-kodni tekshirib ko‘ray. | Aniqlashtirish. |
| 11 | So 8 AM Eastern is 7 AM Central for the driver, right? | Demak, Eastern 8:00 haydovchi uchun Central 7:00, to‘g‘rimi? | Qayta tekshirish. |
| 12 | Please put the time zone on the rate confirmation. | Iltimos, rate confirmation’ga vaqt mintaqasini yozing. | Kelajakdagi xatoning oldini olish. |
| 13 | The appointment in the Relay app is in the site's local time, right? | Relay ilovasidagi appointment binoning mahalliy vaqtida, to‘g‘rimi? | Amazon / ROC bilan. |

## Dialog 21 — Dispatcher ↔ Broker: "8:00 qaysi vaqt bo‘yicha?"

🎧 **Audio:** `audio_mashqlar/dialog_21.mp3` · 🗣 **Ovozlar:** Dispatcher (siz) — Andrew · Broker — Jenny

**Vaziyat:** Memphis (Central) → Atlanta (Eastern) yuki. Rate con’da delivery *"8:00 AM"* deb yozilgan, mintaqa ko‘rsatilmagan. Siz haydovchini Central vaqti bilan rejalashtirgansiz va bu xato ekanini tushunib qolasiz.

**Dispatcher:** Hi, Rachel. This is Alex from Silk Road Trucking, about load 48213. I have a quick question about the delivery time.
> Salom, Reychel. Men Silk Road Trucking’dan Alex, 48213-raqamli yuk bo‘yicha. Delivery vaqti haqida qisqa savolim bor.

**Broker:** Sure, Alex. What's the question?
> Albatta, Alex. Qanday savol?

**Dispatcher:** The rate con says delivery at 8 AM. Is that 8 AM Eastern or Central?
> Rate con’da delivery soat 8:00 deyilgan. Bu Eastern bo‘yicha 8:00 mi yoki Central bo‘yicha?

**Broker:** It's local time for the receiver, so it's 8 AM Eastern. Atlanta is on Eastern time.
> Bu receiverning mahalliy vaqti, ya’ni Eastern bo‘yicha 8:00. Atlanta Eastern vaqtida.

**Dispatcher:** Thank you. I'm glad I asked. I planned it in Central time, so my driver's ETA is 8:30 Eastern.
> Rahmat. So‘raganim yaxshi bo‘ldi. Men Central vaqti bo‘yicha rejalashtirgan edim, shuning uchun haydovchimning ETA’si Eastern bo‘yicha 8:30.

**Broker:** That's 30 minutes late. Can he leave earlier?
> Bu 30 daqiqa kechikish. U ertaroq yo‘lga chiqa oladimi?

**Dispatcher:** Yes. He's on his 10-hour break until 11 PM Central. If he leaves at 11, he'll be there around 7 AM Eastern.
> Ha. U Central bo‘yicha 23:00 gacha 10 soatlik dam olishda. Agar 23:00 da chiqsa, Eastern bo‘yicha taxminan 7:00 da yetib boradi.

**Broker:** Perfect. That works.
> Ajoyib. Bu to‘g‘ri keladi.

**Dispatcher:** Great. I'll tell the driver his appointment is 8 AM Eastern, which is 7 AM on his Central clock.
> Zo‘r. Haydovchiga appointmenti Eastern bo‘yicha 8:00, ya’ni uning Central soati bo‘yicha 7:00 ekanini aytaman.

**Broker:** Good idea. Many drivers get confused there.
> Yaxshi fikr. Ko‘p haydovchilar shu yerda adashadi.

**Dispatcher:** And for next time, could you please put the time zone on the rate confirmation?
> Keyingi safar uchun, iltimos, rate confirmation’ga vaqt mintaqasini yozib bera olasizmi?

**Broker:** Sure, I'll add "Eastern" next to the time and send you an updated rate con.
> Albatta, vaqt yoniga "Eastern" deb yozib, yangilangan rate con yuboraman.

**Dispatcher:** Thank you, Rachel. Have a good night.
> Rahmat, Reychel. Tuningiz xayrli o‘tsin.

### 🔑 Eslab qoling
- *Is that 8 AM Eastern or Central?* — mintaqani har doim so‘rang.
- *It's local time for the receiver.* — 🎧 broker javobi: appointment bino vaqtida.
- *8 AM Eastern, which is 7 AM on his Central clock.* — haydovchiga ikkala vaqtni ayting.
- *Could you please put the time zone on the rate confirmation?*
