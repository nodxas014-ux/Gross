# 📦 Amazon Relay Dispatch — iboralar to‘plami (Inglizcha – O‘zbekcha)

> **Daraja:** B1 · **Jami:** 82 ta ibora
> **Audio:** `audio_mashqlar/01_dispatch_audio.mp3` — faqat inglizcha gaplar, har biridan keyin 1.5 soniya pauza.

**Relay dispatcher kim?** Amazon Relay’da broker yo‘q va narx bo‘yicha telefonda savdolashilmaydi. Yuklar **Relay Load Board**’da tayyor narx bilan turadi, dispatcher ularni filtrlab, tez band qiladi (*book*), haydovchi va mashinani biriktiradi (*assign*). Keyin haydovchiga Amazon qoidalarini tushuntiradi va **performance score**’ni (scorecard) yuqori ushlab turadi. Muammo chiqsa, **Relay Support** bilan gaplashadi (03-fayl).

> ⚠️ **Muhim:** Amazon Relay qoidalari, narxlari va to‘lov shartlari tez-tez o‘zgaradi. Bu yerdagi raqamlar, kodlar va VRID’lar — **misol uchun**. Aniq shartlarni Relay’dagi carrier shartnomasi va Relay Help bo‘limidan tekshiring.

---

## 1. Relay Load Board va yuk tanlash

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 1 | I'm checking the Relay load board for power-only loads out of Dallas. | Relay load board’dan Dallasdan chiqadigan power-only yuklarni qidiryapman. | Kun boshida yuk qidirish. |
| 2 | Let's filter by origin, pickup time, and rate per mile. | Chiqish joyi, pickup vaqti va milga narx bo‘yicha filtrlaylik. | Load board filtrlari. |
| 3 | This one is a round trip. It starts and ends in the same domicile. | Bu round trip — bitta domicile’da boshlanib, o‘sha yerda tugaydi. | Haydovchi uyiga qaytishi kerak bo‘lsa. |
| 4 | This is a one-way load, so the driver will need a reload. | Bu one-way yuk, demak haydovchiga keyin reload (keyingi yuk) kerak bo‘ladi. | Bir tomonlama yukda. |
| 5 | A block is a chunk of time. Amazon plans the tours inside the block. | Block — vaqt bo‘lagi. Amazon shu vaqt ichida tour’larni rejalashtiradi. | Block turini tushuntirish. |
| 6 | The rate is $1,250 for 520 miles. That's about $2.40 a mile. | Narx 520 mil uchun $1,250. Bu milga taxminan $2.40. | RPM hisoblash. |
| 7 | The deadhead to the pickup is 35 miles. | Pickupgacha deadhead (bo‘sh yurish) 35 mil. | Haqiqiy RPM uchun. |
| 8 | Prices on the load board change, so refresh it often. | Load board’da narxlar o‘zgarib turadi, uni tez-tez yangilang. | Narx kuzatish. |
| 9 | Let's book it now before someone else takes it. | Boshqa birov olib qo‘ymasdan hoziroq band qilaylik. | Spot yuklar tez ketadi. |
| 10 | Is this load live or drop and hook? | Bu yuk live’mi yoki drop & hook’mi? | Kutish vaqtini bilish. |
| 11 | This load has two stops. | Bu yukda ikkita stop bor. | Marshrutni tekshirish. |
| 12 | The pickup window is from 2 AM to 4 AM. | Pickup oralig‘i tungi 2:00 dan 4:00 gacha. | Amazon yuklari ko‘pincha tunda. |
| 13 | Let's use Post A Truck so Relay can match us with loads. | Relay bizga yuk moslashtirishi uchun Post A Truck’dan foydalanaylik. | Avtomatik yuk moslashtirish. |
| 14 | We can apply for a contract on this lane. | Bu yo‘nalishda contract (shartnoma)ga ariza bersak bo‘ladi. | Doimiy ish uchun. |
| 15 | The pickup is at a sort center, and the delivery is at a delivery station. | Pickup sort center’da, yetkazish esa delivery station’da. | Facility turini aniqlash. |
| 16 | Check the facility code before you book. | Band qilishdan oldin facility code’ni tekshiring. | Masalan, DFW7 — Dallas hududidagi bino. |
| 17 | This load needs a team because the transit time is short. | Yetkazish vaqti qisqa, shuning uchun bu yukka team kerak. | Masofa uzoq, vaqt kam bo‘lsa. |
| 18 | Is this a box truck load or a tractor load? | Bu box truck yukimi yoki tyagach yukimi? | Uskuna turini aniqlash. |
| 19 | What's the total payout for this block? | Bu block uchun umumiy to‘lov qancha? | Block narxini baholash. |
| 20 | Peak season is coming, so there will be a lot of loads. | Peak season yaqinlashyapti, yuklar ko‘p bo‘ladi. | Prime Day, bayramlar oldidan. |

## 2. Yukni band qilish va haydovchini biriktirish

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 21 | I booked the load. Now I need to assign a driver and a truck. | Yukni band qildim. Endi haydovchi va mashinani biriktirishim kerak. | Band qilgandan keyin darhol. |
| 22 | Please make sure you are added to our Relay account. | Iltimos, Relay akkauntimizga qo‘shilganingizga ishonch hosil qiling. | Yangi haydovchiga. |
| 23 | I assigned you to the load. You should see it in the app now. | Sizni yukka biriktirdim. Endi ilovada ko‘rinishi kerak. | Haydovchiga xabar. |
| 24 | Do you see the trip in your Relay app? | Relay ilovangizda trip ko‘rinyaptimi? | Tekshirish. |
| 25 | Please log in with your own account, not mine. | Iltimos, o‘z akkauntingiz bilan kiring, meniki bilan emas. | Har bir haydovchining o‘z logini bo‘ladi. |
| 26 | The truck number in Relay must match the truck you are driving. | Relay’dagi mashina raqami siz haydayotgan mashina bilan bir xil bo‘lishi shart. | Darvozada tekshiriladi. |
| 27 | I updated the truck number on the load. | Yukdagi mashina raqamini yangiladim. | Mashina almashganda. |
| 28 | If the driver changes, I have to update it before the pickup. | Haydovchi o‘zgarsa, pickupdan oldin yangilashim kerak. | Oxirgi daqiqadagi o‘zgarish. |
| 29 | Don't cancel unless we really have to. It hurts our acceptance score. | Juda zarur bo‘lmasa, bekor qilmang. Bu acceptance ko‘rsatkichimizga zarar. | Jamoaga eslatma. |
| 30 | The closer we cancel to the pickup time, the bigger the penalty. | Pickup vaqtiga qanchalik yaqin bekor qilsak, jarima shunchalik katta. | Relay qoidasi. |
| 31 | I need to find a reload near the delivery. | Yetkazish joyi yaqinidan reload topishim kerak. | Bo‘sh qaytmaslik uchun. |
| 32 | Your next load is already booked. It picks up two hours after you deliver. | Keyingi yukingiz allaqachon band. Yetkazganingizdan 2 soat keyin yuklanadi. | Haydovchiga reja. |

## 3. Haydovchiga topshiriq berish

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 33 | Your pickup is at DFW7. The appointment is at 3 AM. | Pickup’ingiz DFW7 da. Appointment tungi 3:00 da. | Yuk tafsilotlari. |
| 34 | The VRID is in the app. Show it at the gate if they ask. | VRID ilovada. Darvozada so‘rashsa, ko‘rsating. | Darvozaga tayyorgarlik. |
| 35 | Use the QR code in the Relay app to check in at the gate. | Darvozada check-in uchun Relay ilovasidagi QR kodni ishlating. | Amazon’da asosiy check-in usuli. |
| 36 | Please arrive 30 minutes early. Amazon is very strict about time. | Iltimos, 30 daqiqa oldin boring. Amazon vaqtga juda qattiq qaraydi. | On-time ballini saqlash. |
| 37 | Keep the app open and your location on during the whole trip. | Butun yo‘l davomida ilovani ochiq va joylashuvni yoqiq tuting. | App usage ballari uchun. |
| 38 | Follow the route in the app. | Ilovadagi marshrut bo‘yicha yuring. | Amazon marshrutni kuzatadi. |
| 39 | Check in and check out in the app at every stop. | Har bir stopda ilovada check-in va check-out qiling. | Har bir to‘xtashda. |
| 40 | Don't forget your safety vest and closed-toe shoes. | Xavfsizlik jileti va yopiq poyabzalingizni unutmang. | Yard qoidasi — majburiy. |
| 41 | Put the wheel chocks on the trailer when you stop at the door. | Eshik oldida to‘xtaganingizda treyler g‘ildiraklariga tirgak (chock) qo‘ying. | Haydovchining vazifasi. |
| 42 | Do a pre-trip inspection on the trailer before you leave. | Chiqishdan oldin treylerni pre-trip tekshiruvdan o‘tkazing. | Har safar. |
| 43 | Take a picture of the seal and the trailer number. | Plomba va treyler raqamini rasmga oling. | Isbot uchun. |
| 44 | Never cut the seal. Only the receiving site can cut it. | Hech qachon plombani kesmang. Uni faqat qabul qiluvchi bino kesadi. | Qat’iy qoida. |
| 45 | Follow the yard instructions in the app. | Ilovadagi yard ko‘rsatmalariga amal qiling. | Qaysi qator, qaysi joy. |
| 46 | If anything looks wrong, call me before you leave the yard. | Biror narsa noto‘g‘ri ko‘rinsa, yarddan chiqishdan oldin menga qo‘ng‘iroq qiling. | Muammoni joyida hal qilish. |
| 47 | Take your 10-hour break before the pickup, so you have full hours. | Pickupdan oldin 10 soatlik dam oling, shunda soatlaringiz to‘liq bo‘ladi. | Tungi yuklar oldidan. |
| 48 | Call me as soon as you check out. | Check-out qilishingiz bilan menga qo‘ng‘iroq qiling. | Keyingi rejani aytish uchun. |
| 49 | The yard is very busy at night. Drive slowly. | Kechasi yard juda gavjum bo‘ladi. Sekin haydang. | Xavfsizlik eslatmasi. |
| 50 | After delivery, drop the trailer in the spot the app shows you. | Yetkazgandan keyin treylerni ilova ko‘rsatgan joyga qoldiring. | Drop qilishda. |

## 4. Power-only va Amazon treylerlari

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 51 | This is a power-only load. You will pull an Amazon trailer. | Bu power-only yuk. Siz Amazon treylerini tortasiz. | Eng ko‘p uchraydigan Relay yuki. |
| 52 | The loaded trailer is waiting in the yard. | Yuklangan treyler yardda kutib turibdi. | Drop & hook. |
| 53 | Pick up an empty trailer at the first stop and bring it to the second stop. | Birinchi stopda bo‘sh treyler olib, ikkinchi stopga olib boring. | Bo‘sh treyler ko‘chirish. |
| 54 | Check the tires, the lights, and the air lines before you hook. | Ulashdan oldin shinalar, chiroqlar va havo shlanglarini tekshiring. | Pre-trip. |
| 55 | Make sure the trailer number matches the one in the app. | Treyler raqami ilovadagi bilan bir xil ekaniga ishonch hosil qiling. | Noto‘g‘ri treylerni olmaslik uchun. |
| 56 | If the trailer is damaged, report it in the app and call me. | Treyler shikastlangan bo‘lsa, ilovada xabar bering va menga qo‘ng‘iroq qiling. | Buzuq treyler. |
| 57 | Raise the landing gear all the way before you leave. | Chiqishdan oldin treyler oyoqlarini (landing gear) oxirigacha ko‘taring. | Xavfsizlik. |
| 58 | Do a tug test to make sure the fifth wheel is locked. | Fifth wheel qulflanganiga ishonch hosil qilish uchun tug test qiling. | Ulangandan keyin. |
| 59 | Don't take a trailer that isn't assigned to you. | Sizga biriktirilmagan treylerni olmang. | Qat’iy qoida. |
| 60 | Check that our insurance covers non-owned trailers. | Sug‘urtamiz bizga tegishli bo‘lmagan treylerlarni ham qoplashini tekshiring. | Power-only boshlashdan oldin. |

## 5. Performance score (scorecard)

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 61 | Our performance score is based on our last six weeks of loads. | Performance score’imiz oxirgi olti haftalik yuklarga asoslanadi. | Scorecard’ni tushuntirish. |
| 62 | Amazon looks at four metrics: on-time, acceptance, app usage, and disruption-free. | Amazon to‘rtta ko‘rsatkichga qaraydi: vaqtida yetish, acceptance, ilovadan foydalanish va uzilishsiz tashish. | Asosiy bilim. |
| 63 | Our overall score is the same as our lowest metric. | Umumiy ballimiz eng past ko‘rsatkichimizga teng. | Nega har bir ko‘rsatkich muhim. |
| 64 | We need a B or higher to get contracts. | Contract olish uchun B yoki undan yuqori baho kerak. | Maqsad qo‘yish. |
| 65 | One late arrival can bring down our on-time score. | Bitta kechikish on-time ballimizni tushirib yuborishi mumkin. | Haydovchilarga eslatma. |
| 66 | On-time is based on the check-in time at the site. | On-time ko‘rsatkichi binoga check-in qilingan vaqtga qarab hisoblanadi. | Nega erta check-in muhim. |
| 67 | When drivers don't use the app, our app usage score goes down. | Haydovchilar ilovadan foydalanmasa, app usage ballimiz tushadi. | Haydovchilarga eslatma. |
| 68 | Our goal is to keep an A on the scorecard. | Maqsadimiz — scorecard’da A ni saqlab qolish. | Jamoa maqsadi. |
| 69 | Our score dropped this week. Let's see which metric is the problem. | Bu hafta ballimiz tushdi. Qaysi ko‘rsatkich muammo ekanini ko‘raylik. | Haftalik tahlil. |
| 70 | If our score is low, we lose early access to loads. | Ballimiz past bo‘lsa, yuklarga erta kirish imkonini yo‘qotamiz. | Oqibatini tushuntirish. |

## 6. Haftalik invoys va to‘lov

| # | 🇺🇸 Inglizcha gap | 🇺🇿 O‘zbekcha tarjimasi | 💡 Qachon ishlatiladi |
|---|---|---|---|
| 71 | Let's check this week's invoice in Relay. | Bu haftalik invoysni Relay’da tekshiraylik. | Har hafta. |
| 72 | The payment for this load is lower than the booking price. | Bu yuk uchun to‘lov band qilingan narxdan past. | Farq topilganda. |
| 73 | We need to open a dispute for this load. | Bu yuk bo‘yicha dispute (e’tiroz) ochishimiz kerak. | To‘lov noto‘g‘ri bo‘lsa. |
| 74 | Upload the BOL and the photos to the dispute. | Dispute’ga BOL va rasmlarni yuklang. | Dalil bilan. |
| 75 | Don't wait too long. Disputes have a deadline. | Ko‘p kutmang. Dispute’ning muddati bor. | Muddatni o‘tkazib yubormaslik. |
| 76 | Detention was not added to the payment. | Detention to‘lovga qo‘shilmagan. | Kutish puli tushmaganda. |
| 77 | Amazon cancelled this load late. Let's ask for compensation. | Amazon bu yukni kech bekor qildi. Kompensatsiya so‘raylik. | Amazon tomonidan bekor qilinganda. |
| 78 | Keep all the app timestamps. We may need them later. | Ilovadagi barcha vaqt belgilarini saqlang. Keyin kerak bo‘lishi mumkin. | Dalil to‘plash. |
| 79 | We booked it at $1,250, but we were paid $1,100. | Biz uni $1,250 ga band qilgandik, lekin $1,100 to‘landi. | Farqni aniq aytish. |
| 80 | I'll call Relay Support and ask for a case number. | Relay Support’ga qo‘ng‘iroq qilib, case raqamini so‘rayman. | Murojaatni qayd etish. |
| 81 | Let's write down the case number and the date. | Case raqami va sanani yozib qo‘yaylik. | Keyin kuzatish uchun. |
| 82 | The dispute was approved. The money will be on the next invoice. | Dispute tasdiqlandi. Pul keyingi invoysda bo‘ladi. | Ijobiy natija. |

---

## 📞 Haydovchiga Relay yukini topshirish shabloni

> **Your pickup is at ______** *(facility code)* **at ______** *(time)*.
> **It's a ______** *(power-only / live / drop and hook)* **load to ______.**
> **Check in with the QR code in the Relay app, keep your location on, and follow the yard instructions.**
> **Wear your vest, chock the wheels, and don't cut the seal.**

*Pickup’ingiz ____ da, soat ____ da. Bu ____ yuk, ____ ga boradi. Relay ilovasidagi QR kod bilan check-in qiling, joylashuvni yoqiq tuting va yard ko‘rsatmalariga amal qiling. Jilet kiying, g‘ildiraklarga tirgak qo‘ying va plombani kesmang.*

## ✅ Relay dispatcherning oltin qoidalari

1. **Bekor qilishdan qoching.** Pickupga qanchalik yaqin bekor qilsangiz, acceptance balli shunchalik ko‘p tushadi.
2. **Haydovchi ilovadan to‘g‘ri foydalansin** — check-in, check-out, joylashuv. Bu alohida ko‘rsatkich.
3. **Erta yetib boring.** On-time binoga check-in qilingan vaqtga qarab hisoblanadi.
4. **Har bir muammoni case raqami bilan qayd eting** va invoysni har hafta tekshiring.
5. **Eng past ko‘rsatkichingiz — sizning umumiy bahoingiz.** Bitta zaif joy hammasini tushiradi.

**Manbalar:** [Relay performance score](https://relay.amazon.com/blog/amazon-relay-performance-score) · [Relay’dagi yuk turlari](https://relay.amazon.com/blog/trucking-work-amazon-relay) · [Power-only yuklar](https://relay.amazon.com/blog/load-types-programs/power-only-loads-on-amazon-relay)
