# 🛰️ ROC bilan ishlash qoidalari

> Amaldagi ish tajribasi asosida tuzilgan qisqa qoidalar. Amazon qoidalari o‘zgarib turadi: shubha bo‘lsa, ROC’dan so‘rang.

## 1. Qo‘ng‘iroq qanday boshlanadi?

Siz qayta qo‘ng‘iroq (callback) so‘raysiz, **ROC sizga qo‘ng‘iroq qiladi**. Yuk ma’lumotini ROC aytadi, siz tasdiqlaysiz.

| Kim | Inglizcha | O‘zbekcha |
|---|---|---|
| ROC | Hello, my name is Maria from Amazon ROC. How are you doing today? | Salom, ismim Maria, Amazon ROC’dan. Ishlaringiz qalay? |
| Siz | I’m doing well, thank you for asking. How about you? | Yaxshi, rahmat. O‘zingiz-chi? |
| ROC | I’m calling regarding your requested callback for the load ID ending with Z, X, C, V. Is that correct? | Oxiri ZXCV bo‘lgan yuk bo‘yicha qo‘ng‘iroq qilyapman. To‘g‘rimi? |
| Siz | Yes, that’s correct. | Ha, to‘g‘ri. |
| ROC | How can I help you? | Qanday yordam bera olaman? |

<div class="guide-goto"><button type="button" class="btn" data-goto-dialog="24">▶ Dialog 24: Bo‘sh konteyner bormi?</button></div>


## 2. Bobtail yoki Cancel?

| Vaziyat | Nima qilinadi |
|---|---|
| Yuk **1 pickup + 1 delivery** (bo‘sh yoki yuklangan), treyler yo‘q | Bobtail **qilinmaydi** → **Cancel** |
| Yuk **3 yoki undan ortiq stop’li**, birinchi yoki oxirgi stop’i **bo‘sh treyler**, joyda esa treyler yo‘q | **Bobtail** |
| Yuk **3 yoki undan ortiq stop’li**, shu stop’dan keyin **yuklangan leg** bor, joyda esa yuk yoki bo‘sh treyler yo‘q | **Bobtail** |

<div class="guide-goto"><button type="button" class="btn" data-goto-dialog="27">▶ Dialog 27: Ko‘p stop’li yuk — Bobtail</button></div>

<div class="guide-goto"><button type="button" class="btn" data-goto-dialog="29">▶ Dialog 29: 1 pickup + 1 delivery — Cancel</button></div>

### Bobtail’ni yopish

Bobtail’ni **haydovchi o‘zi**, telefonidagi Relay ilovasidan yopadi. Ilova yetib kelganini o‘zi aniqlamasa:

1. **Navigate to site** — joyga navigatsiyani oching.
2. **Report delay** (*Running late?* qismida) — kechikishni bildirish.
3. *Report Arrival Issue* oynasida **App Not Detecting Arrival** — ilova yetib kelganimni aniqlamayapti.
4. *Are You at the Yard?* (yard’damisiz?) savoliga **Yes** — ha.

> ⚠️ 4-qadamda ilova *You must be at a facility to proceed* deb yozadi: **Yes** faqat haydovchi haqiqatan joyda bo‘lsa bosiladi. Hali yo‘lda bo‘lsa — **Not Yet**. Joyga bormaydigan bo‘lsa, bobtail’ni nima qilishni ROC’dan so‘rang.

Haydovchiga aytish uchun:

- *Please close the bobtail in your Relay app.* — Bobtail’ni Relay ilovangizdan yoping.
- *Tap "App Not Detecting Arrival", then tap "Yes".* — "App Not Detecting Arrival"ni, keyin "Yes"ni bosing.

## 3. Kechikishni kim report qiladi?

| Sabab | Kim report qiladi |
|---|---|
| **Amazon sababi:** Amazon redirection, Amazon planning error | **ROC** report qiladi |
| **Boshqa sabablar:** navbat, tirbandlik, navigatsiya va hokazo | ROC faqat **izoh** yozadi. Report’ni **AI assistant** yoki **carrier’ning o‘zi** qiladi |

<div class="guide-goto"><button type="button" class="btn" data-goto-dialog="25">▶ Dialog 25: ROC faqat izoh yozadi</button></div>

<div class="guide-goto"><button type="button" class="btn" data-goto-dialog="28">▶ Dialog 28: Amazon redirection</button></div>


## 4. Treyler buzuq bo‘lsa

**Treyler joyda (site’da) buzuq** — u yerda xodim bor-yo‘qligidan qat’i nazar:

- yuk **cancel** yoki **bobtail** qilinadi (2-bo‘limdagi qoida bo‘yicha), **yoki**
- **work order** ochiladi va treyler **tuzatilgandan keyin** olib ketiladi.

**Treyler yo‘lda buzildi:**

1. Xavfsiz joyda **to‘xtang**.
2. ROC bilan gaplashib, **work order** ochtiring.
3. Mexanik kelib tuzatadi.
4. **Faqat shundan keyin** yo‘lni davom ettiring.

<div class="guide-goto"><button type="button" class="btn" data-goto-dialog="30">▶ Dialog 30: Joyda treyler buzuq</button></div>

<div class="guide-goto"><button type="button" class="btn" data-goto-dialog="33">▶ Dialog 33: Treyler yo‘lda buzildi</button></div>


## 5. Ko‘p uchraydigan nosozliklar

| Inglizcha | O‘zbekcha |
|---|---|
| The tire is flat. / I have a flat tire. | Shina yorilgan. |
| The lights are not working. | Chiroqlar ishlamayapti. |
| The trailer is leaking air. / It has an air leak. | Treylerdan havo chiqyapti. |

> *Air **licking*** emas — *air **leaking***. *Lick* — "yalamoq" degani.
