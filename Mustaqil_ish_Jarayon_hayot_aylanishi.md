<div align="center">

# O'ZBEKISTON RESPUBLIKASI  
# OLIY TA'LIM, FAN VA INNOVATSIYALAR VAZIRLIGI

---

**\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ UNIVERSITETI**

**\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ fakulteti**

<br><br><br><br>

# MUSTAQIL ISH

## Fan: Operatsion tizimlar

<br>

### Mavzu: Sxema yordamida jarayonning hayot aylanishini modellashtirish (Yangi → Tayyor → Ishlayotgan → Kutish → Tugatilgan)

<br><br><br><br>

<div align="right">

**Bajardi:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ guruh talabasi  
\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

**Qabul qildi:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

</div>

<br><br><br><br>

**\_\_\_\_\_\_\_\_\_\_ — 2026-yil**

</div>

<div style="page-break-after: always;"></div>

---

# MUNDARIJA (REJA)

1. **KIRISH** .................................................................................. 3

2. **I BOB. JARAYON TUSHUNCHASI VA UNING ASOSLARI**
   - 1.1. Jarayon (process) nima? ......................................................... 4
   - 1.2. Dastur va jarayon o'rtasidagi farq .......................................... 5
   - 1.3. Jarayonning tuzilishi va manzil fazosi ..................................... 6
   - 1.4. Jarayonni boshqarish bloki (PCB) ......................................... 7

3. **II BOB. JARAYONNING HOLATLARI (HAYOT AYLANISHI)**
   - 2.1. Holatlar modeli haqida umumiy tushuncha ........................... 8
   - 2.2. Yangi (New) holati ................................................................. 9
   - 2.3. Tayyor (Ready) holati ............................................................ 10
   - 2.4. Ishlayotgan (Running) holati ............................................... 11
   - 2.5. Kutish (Waiting / Blocked) holati ......................................... 12
   - 2.6. Tugatilgan (Terminated) holati ............................................. 13

4. **III BOB. HOLATLAR ORASIDAGI O'TISHLAR VA SXEMA**
   - 3.1. Jarayon holatlari diagrammasi ............................................. 14
   - 3.2. O'tishlarning batafsil tahlili ................................................. 15
   - 3.3. Ikki va uch holatli modellar ................................................. 16

5. **IV BOB. JARAYONNI BOSHQARISH MEXANIZMLARI**
   - 4.1. Kontekstni almashtirish (Context Switch) ........................... 17
   - 4.2. Rejalashtirish (Scheduling) va navbatlar ............................. 18

6. **V BOB. AMALIY MISOLLAR VA MODELLASHTIRISH**
   - 5.1. Hayotiy va texnik misollar ................................................... 19
   - 5.2. Soxta kod (pseudocode) orqali modellashtirish .................. 19

7. **XULOSA** ................................................................................. 20

8. **FOYDALANILGAN ADABIYOTLAR** ........................................ 20

<div style="page-break-after: always;"></div>

---

# KIRISH

Zamonaviy axborot texnologiyalari dunyosida kompyuter tizimlari bir vaqtning o'zida ko'plab vazifalarni bajaradi. Matn muharririda hujjat yozayotganda, fonda musiqa tinglashimiz, brauzerda bir nechta sahifa ochib qo'yishimiz va antivirus dasturining ishlab turishi — bularning barchasi bir vaqtda amalga oshadi. Bu hodisalarning hammasi **operatsion tizim (OT)** tomonidan boshqariladigan **jarayonlar (process)** orqali ro'yobga chiqadi.

**Jarayon** — bu bajarilish jarayonidagi dasturdir. Operatsion tizimning eng muhim vazifalaridan biri aynan jarayonlarni yaratish, ularni boshqarish, protsessor (CPU) vaqtini taqsimlash va ular tugaganda resurslarni bo'shatishdan iborat. Bitta protsessor bir vaqtning o'zida faqat bitta buyruqni bajara olishiga qaramay, foydalanuvchiga ko'plab dasturlar parallel ishlayotgandek tuyuladi. Buning sababi shundaki, OT protsessor vaqtini juda qisqa bo'laklarga bo'lib, jarayonlar o'rtasida tez-tez almashtirib turadi. Bu mexanizmni tushunish uchun esa jarayonning **hayot aylanishini (life cycle)** bilish zarur.

Har bir jarayon o'zining yaratilishidan to tugatilishigacha bo'lgan davrda turli **holatlar (states)** orqali o'tadi. Bu holatlar quyidagilardan iborat:

- **Yangi (New)** — jarayon endigina yaratilmoqda;
- **Tayyor (Ready)** — jarayon protsessorni kutib turibdi;
- **Ishlayotgan (Running)** — jarayon protsessor tomonidan bajarilmoqda;
- **Kutish (Waiting / Blocked)** — jarayon biror hodisa yoki resursni kutmoqda;
- **Tugatilgan (Terminated)** — jarayon o'z ishini yakunladi.

Ushbu mustaqil ishning **maqsadi** — jarayonning hayot aylanishini sxema (diagramma) yordamida modellashtirib, har bir holat va ular orasidagi o'tishlarni batafsil yoritishdan iborat.

Ishning **vazifalari** quyidagicha:
1. Jarayon tushunchasi va uning OT dagi o'rnini ochib berish;
2. Jarayonning beshta asosiy holatini tavsiflash;
3. Holatlar orasidagi o'tishlarni sxema orqali ko'rsatish va izohlash;
4. Jarayonni boshqarish mexanizmlarini (PCB, kontekst almashinuvi, rejalashtirish) tahlil qilish;
5. Amaliy misollar va soxta kod orqali modelni mustahkamlash.

Ishning **dolzarbligi** shundaki, jarayonlar nazariyasini tushunmasdan turib zamonaviy operatsion tizimlar (Windows, Linux, macOS, Android), serverlar va hatto mikrokontrollerlarning ishlash prinsipini to'liq anglab bo'lmaydi. Bu bilim dasturchilar, tizim ma'murlari va kompyuter muhandislari uchun poydevor hisoblanadi.

<div style="page-break-after: always;"></div>



# I BOB. JARAYON TUSHUNCHASI VA UNING ASOSLARI

## 1.1. Jarayon (process) nima?

**Jarayon (ing. *process*)** — bu protsessor tomonidan bajarilayotgan dasturning aktiv (faol) nusxasidir. Boshqacha aytganda, diskda saqlanib turgan passiv dastur kodi operativ xotiraga yuklanib, protsessor uni bajara boshlaganda u **jarayon**ga aylanadi.

Jarayon tushunchasini quyidagicha izohlash mumkin: agar dastur — bu oshpazlik kitobidagi retsept (yo'riqnoma, kod) bo'lsa, jarayon — bu retsept asosida ovqat tayyorlash harakatining o'zidir. Bir retsept (dastur) asosida bir necha marta yoki bir vaqtning o'zida bir nechta ovqat (jarayon) tayyorlash mumkin.

Har bir jarayon o'z ichiga quyidagilarni oladi:
- **Dastur kodi (text section)** — bajarilayotgan buyruqlar to'plami;
- **Dastur hisoblagichi (Program Counter, PC)** — keyingi bajariladigan buyruq manzili;
- **Protsessor registrlari** — joriy hisoblash holatini saqlovchi qiymatlar;
- **Stek (stack)** — vaqtinchalik ma'lumotlar, funksiya parametrlari va qaytish manzillari;
- **Ma'lumotlar bo'limi (data section)** — global o'zgaruvchilar;
- **Uyum (heap)** — dastur ishlash vaqtida dinamik ajratiladigan xotira.

Jarayon operatsion tizimning eng asosiy abstraksiyalaridan biri bo'lib, u resurslarni (protsessor, xotira, fayllar, qurilmalar) egallash va boshqarish birligi sifatida xizmat qiladi.

## 1.2. Dastur va jarayon o'rtasidagi farq

Ko'pchilik "dastur" va "jarayon" tushunchalarini bir xil deb o'ylaydi, biroq ular o'rtasida tub farq mavjud. Quyidagi jadval bu farqni aniq ko'rsatadi:

| Mezon | Dastur (Program) | Jarayon (Process) |
|-------|------------------|-------------------|
| **Holati** | Passiv (faol emas) | Aktiv (faol) |
| **Joylashuvi** | Diskda saqlanadi | Operativ xotirada (RAM) |
| **Mavjudligi** | Doimiy (o'chirilguncha) | Vaqtinchalik (tugaguncha) |
| **Tabiati** | Buyruqlar to'plami (fayl) | Bajarilayotgan harakat |
| **Resurslar** | Resurs talab qilmaydi | CPU, xotira, fayllarni egallaydi |
| **Nusxalari** | Bitta fayl | Bir dasturdan ko'p jarayon bo'lishi mumkin |

Masalan, kompyuteringizdagi `chrome.exe` fayli — bu **dastur**. Brauzerni ochganingizda esa har bir oyna yoki tab uchun alohida **jarayon** yaratilishi mumkin. Demak, bitta dastur (`chrome.exe`) bir vaqtning o'zida o'nlab jarayonlarga ega bo'lishi mumkin.

## 1.3. Jarayonning tuzilishi va manzil fazosi

Operativ xotirada har bir jarayon o'ziga ajratilgan **manzil fazosida (address space)** joylashadi. Bu fazo odatda quyidagi to'rt asosiy bo'limga bo'linadi:

```
   Yuqori manzillar
  +------------------+
  |      STACK       |   <- Funksiya chaqiruvlari, lokal o'zgaruvchilar
  |        |         |      (pastga o'sadi)
  |        v         |
  |                  |
  |   (bo'sh joy)    |
  |                  |
  |        ^         |
  |        |         |
  |       HEAP       |   <- Dinamik xotira (malloc, new)
  +------------------+      (yuqoriga o'sadi)
  |   DATA (BSS)     |   <- Global va statik o'zgaruvchilar
  +------------------+
  |   TEXT (CODE)    |   <- Dastur buyruqlari (faqat o'qish)
  +------------------+
   Quyi manzillar
```

Bunday tuzilma har bir jarayonning boshqalardan **izolyatsiya (himoyalanish)** qilinishini ta'minlaydi. Ya'ni bir jarayon boshqa jarayonning xotirasiga ruxsatsiz kira olmaydi — bu tizim barqarorligi va xavfsizligi uchun juda muhim.

## 1.4. Jarayonni boshqarish bloki (PCB — Process Control Block)

Operatsion tizim har bir jarayon haqidagi barcha ma'lumotlarni **Jarayonni boshqarish bloki (PCB — Process Control Block)** deb ataluvchi maxsus ma'lumotlar tuzilmasida saqlaydi. PCB ni jarayonning "pasporti" yoki "shaxsiy ishi" deb tasavvur qilish mumkin.

PCB tarkibiga quyidagilar kiradi:

| Maydon | Tavsifi |
|--------|---------|
| **Jarayon identifikatori (PID)** | Har bir jarayonning yagona raqami |
| **Jarayon holati (state)** | New, Ready, Running, Waiting, Terminated |
| **Dastur hisoblagichi (PC)** | Keyingi bajariladigan buyruq manzili |
| **Protsessor registrlari** | Akkumulyator, indeks registrlar va h.k. |
| **Xotira boshqaruvi ma'lumotlari** | Bazaviy va chegara registrlari, sahifalar jadvali |
| **Rejalashtirish ma'lumotlari** | Jarayon prioriteti (ustuvorligi), navbat ko'rsatkichlari |
| **Hisob-kitob ma'lumotlari** | CPU dan foydalanish vaqti, chegaralar |
| **Kiritish-chiqarish holati** | Ochilgan fayllar, ajratilgan qurilmalar ro'yxati |

PCB jarayonning hayot aylanishida markaziy rol o'ynaydi. Aynan **holat (state)** maydoni jarayon hozir qaysi bosqichda turganini bildiradi. Kontekst almashinuvi vaqtida ham protsessorning joriy holati shu blokga saqlanadi va keyinchalik tiklanadi.

<div style="page-break-after: always;"></div>



# II BOB. JARAYONNING HOLATLARI (HAYOT AYLANISHI)

## 2.1. Holatlar modeli haqida umumiy tushuncha

Jarayon o'zining "tug'ilishidan" to "o'lishigacha" bo'lgan davrda turli **holatlarda (states)** bo'ladi. Bu holatlar majmuasi jarayonning **hayot aylanishi (process life cycle)** deb ataladi. Operatsion tizim har bir jarayonning holatini kuzatib boradi va kerakli paytda bir holatdan ikkinchisiga o'tkazadi.

Klassik (beshta holatli) modelda jarayon quyidagi holatlardan birida bo'lishi mumkin:

1. **Yangi (New)** — jarayon yaratilmoqda;
2. **Tayyor (Ready)** — protsessorni kutib turibdi;
3. **Ishlayotgan (Running)** — protsessorda bajarilmoqda;
4. **Kutish (Waiting / Blocked)** — biror hodisani kutmoqda;
5. **Tugatilgan (Terminated / Exit)** — ishini tugatdi.

Muhim qoida: **bitta protsessor (yadro) bir vaqtning o'zida faqat bitta jarayonni "Ishlayotgan" holatda saqlay oladi.** Boshqa jarayonlar esa "Tayyor" yoki "Kutish" holatlarida navbat kutib turadi. Ko'p yadroli protsessorlarda esa har bir yadro bitta jarayonni bajarishi mumkin.

Quyida har bir holat alohida va batafsil tahlil qilinadi.

## 2.2. Yangi (New) holati

**Yangi (New)** — jarayonning hayot aylanishidagi birinchi, boshlang'ich holati. Bu holatda jarayon endigina **yaratilmoqda**, lekin hali protsessor tomonidan bajarilishga tayyor emas.

Bu bosqichda operatsion tizim quyidagi amallarni bajaradi:
- Jarayon uchun yangi **PCB (boshqaruv bloki)** yaratadi;
- Yagona **PID (identifikator)** beradi;
- Boshlang'ich resurslarni rejalashtiradi;
- Dastur kodini diskdan operativ xotiraga yuklash uchun tayyorgarlik ko'radi.

Jarayon "Yangi" holatda bo'lganida u hali operativ xotiraga to'liq joylashtirilmagan bo'lishi mumkin. Operatsion tizim xotira va boshqa resurslarning yetarliligini tekshiradi. Agar tizimda juda ko'p jarayon mavjud bo'lsa, OT yangi jarayonni darhol "Tayyor" holatga o'tkazmasligi mumkin — bu **ortiqcha yuklanishning** oldini oladi.

**Misol:** Foydalanuvchi `Word` dasturini ishga tushirish uchun belgini ikki marta bosganida, dastlab jarayon aynan "Yangi" holatida bo'ladi — tizim uni ro'yxatga olib, resurslarni tayyorlaydi.

## 2.3. Tayyor (Ready) holati

**Tayyor (Ready)** — jarayon protsessorda bajarilishga to'liq tayyor, biroq hozircha protsessor band bo'lgani uchun **navbat kutib turgan** holat.

Bu holatdagi jarayonlarning barcha zarur resurslari (xotira va h.k.) tayyorlangan bo'ladi — ulardan faqat bittasi yetishmaydi: **protsessor (CPU)**. "Tayyor" holatdagi jarayonlar maxsus **tayyorlik navbatiga (ready queue)** joylanadi. Bu navbat odatda bog'langan ro'yxat (linked list) ko'rinishida amalga oshiriladi.

Operatsion tizimning **rejalashtiruvchisi (scheduler)** aynan shu navbatdan keyingi bajariladigan jarayonni tanlaydi. Tanlash turli algoritmlar asosida amalga oshirilishi mumkin:
- **FCFS** (First Come First Served) — kim oldin kelsa, o'sha oldin xizmat oladi;
- **SJF** (Shortest Job First) — eng qisqa jarayon birinchi;
- **Priority** — ustuvorlik (prioritet) bo'yicha;
- **Round Robin** — har bir jarayonga teng vaqt bo'lagi (time slice).

**Muhim:** "Tayyor" holatdagi jarayon to'sib qo'yilmagan (bloklanmagan) — u faqat protsessor bo'shashini kutmoqda. Bu holat bilan "Kutish" holatini chalkashtirmaslik kerak.

## 2.4. Ishlayotgan (Running) holati

**Ishlayotgan (Running)** — jarayon hozirda protsessor tomonidan haqiqatan **bajarilayotgan** holat. Bu holatda jarayonning buyruqlari protsessorda birin-ketin ijro etiladi.

Yuqorida ta'kidlanganidek, bir protsessor yadrosida faqat bitta jarayon "Ishlayotgan" holatda bo'la oladi. Rejalashtiruvchi "Tayyor" navbatidan jarayonni tanlab, unga protsessorni berganida (bu jarayon **dispatch** deb ataladi), jarayon "Ishlayotgan" holatga o'tadi.

"Ishlayotgan" holatdan jarayon uch xil yo'l bilan chiqishi mumkin:
1. **Vaqt tugashi (timeout):** Round Robin algoritmida jarayonga berilgan vaqt bo'lagi (kvant) tugaganda, OT uni majburan to'xtatib, yana "Tayyor" holatga qaytaradi (**preemption**).
2. **Kiritish-chiqarish so'rovi (I/O request):** Jarayon diskdan ma'lumot o'qish, tarmoqdan javob kutish kabi amalni so'rasa, u "Kutish" holatga o'tadi.
3. **Tugash (exit):** Jarayon barcha buyruqlarini bajarib bo'lsa, "Tugatilgan" holatga o'tadi.

Aynan shu holatda jarayon o'zining asosiy ishini — hisoblashlarni amalga oshiradi.

## 2.5. Kutish (Waiting / Blocked) holati

**Kutish (Waiting yoki Blocked)** — jarayon biror **tashqi hodisa** yoki **resurs** tayyor bo'lishini kutib, vaqtincha to'xtatilgan holat.

Bu holatga jarayon quyidagi sabablarga ko'ra o'tishi mumkin:
- **Kiritish-chiqarish (I/O) amali:** diskdan fayl o'qish, printerga chiqarish, klaviaturadan ma'lumot kutish;
- **Tarmoq so'rovi:** serverdan javob kutish;
- **Resursni kutish:** band bo'lgan resurs (masalan, semafor, qulf) bo'shashini kutish;
- **Signal yoki hodisani kutish:** boshqa jarayondan signal kelishini kutish.

Muhim jihat: "Kutish" holatidagi jarayon protsessorni band qilmaydi. Bu juda mantiqiy — agar jarayon baribir diskdan ma'lumot kelishini kutayotgan bo'lsa, protsessorni behuda band qilib turishi tizim samaradorligini pasaytirgan bo'lardi. Shu sababli OT bu jarayonni "Kutish" navbatiga (**waiting/blocked queue**) joylab, protsessorni boshqa "Tayyor" jarayonga beradi.

Kutilayotgan hodisa sodir bo'lganida (masalan, diskdan ma'lumot keldi), jarayon **darhol "Ishlayotgan" holatga emas, balki avval "Tayyor" holatga** o'tadi. Chunki protsessor o'sha paytda boshqa jarayon bilan band bo'lishi mumkin — shuning uchun u yana navbatga turishi kerak.

## 2.6. Tugatilgan (Terminated) holati

**Tugatilgan (Terminated yoki Exit)** — jarayonning hayot aylanishidagi oxirgi holat. Bu holatda jarayon o'z ishini yakunlagan va endi bajarilmaydi.

Jarayon ikki xil sababga ko'ra tugatilishi mumkin:
1. **Oddiy (normal) tugash:** jarayon barcha buyruqlarini muvaffaqiyatli bajarib, o'z-o'zidan tugaydi (masalan, `exit()` chaqirig'i orqali).
2. **Majburiy (abnormal) tugash:** quyidagi sabablarga ko'ra:
   - Jiddiy xato yuz berdi (masalan, nolga bo'lish, ruxsatsiz xotiraga murojaat);
   - Foydalanuvchi yoki ota-jarayon (parent) uni to'xtatdi (`kill` buyrug'i);
   - Resurs chegarasidan oshib ketdi.

Jarayon tugatilganda, operatsion tizim:
- Unga ajratilgan barcha resurslarni (xotira, fayllar, qurilmalar) **bo'shatadi**;
- PCB ni ro'yxatdan o'chiradi.

Ba'zi tizimlarda jarayon to'liq o'chirilishidan oldin **"zombi" (zombie)** holatida qoladi — ya'ni u tugagan, lekin uning natijasini (chiqish kodini) ota-jarayon hali o'qib olmagan. Ota-jarayon natijani o'qib olgach (`wait()` chaqirig'i), jarayon to'liq yo'q qilinadi.

<div style="page-break-after: always;"></div>



# III BOB. HOLATLAR ORASIDAGI O'TISHLAR VA SXEMA

## 3.1. Jarayon holatlari diagrammasi

Jarayonning hayot aylanishini eng yaxshi tushuntiruvchi vosita — bu **holatlar diagrammasi (state diagram)**. Unda har bir holat to'rtburchak bilan, holatlar orasidagi o'tishlar esa o'qlar bilan ko'rsatiladi. Quyida beshta holatli klassik modelning to'liq sxemasi keltirilgan:

```
                            ┌─────────────────────────────────────┐
                            │                                     │
                            │            dispatch                 │
                            │         (rejalashtirish)            │
         qabul             │                                     ▼
       (admit)        ┌────┴─────┐                        ┌──────────────┐
  ┌──────────────────►│  TAYYOR  │◄───────────────────────│  ISHLAYOTGAN │
  │                   │ (Ready)  │      timeout / vaqt    │  (Running)   │
┌─┴─────┐             └────┬─────┘      tugashi (uzilish) └───┬──────┬───┘
│ YANGI │                  ▲                                  │      │
│ (New) │                  │                                  │      │
└───────┘                  │ hodisa sodir bo'ldi              │      │ exit
                           │ (event occurs)                  │      │ (tugash)
                           │                                  │      │
                      ┌────┴──────┐    I/O yoki hodisa        │      ▼
                      │  KUTISH   │◄──── kutish ──────────────┘  ┌──────────────┐
                      │ (Waiting) │      (I/O wait)              │  TUGATILGAN  │
                      └───────────┘                             │ (Terminated) │
                                                                └──────────────┘
```

**Sxemaning soddalashtirilgan chiziqli ko'rinishi (mavzu talabiga mos):**

```
  YANGI  ──admit──►  TAYYOR  ──dispatch──►  ISHLAYOTGAN  ──exit──►  TUGATILGAN
                       ▲                        │
                       │                        │ I/O so'rovi
              hodisa   │                        ▼
              sodir    └──────  KUTISH  ◄────────
              bo'ldi
```

Bu diagramma jarayonning butun "hayotini" — yaratilishidan tugashigacha bo'lgan barcha mumkin bo'lgan yo'llarni ko'rsatadi.

## 3.2. O'tishlarning batafsil tahlili

Diagrammadagi har bir o'q (strelka) ma'lum bir **o'tishni (transition)** bildiradi. Quyida ularning har biri batafsil tahlil qilinadi:

### 1) Yangi → Tayyor (Admit / Qabul qilish)
Operatsion tizim jarayonni qabul qilishga tayyor bo'lganda (xotira va resurslar yetarli bo'lsa), jarayonni "Yangi" holatdan "Tayyor" holatga o'tkazadi. Bu qaror **uzoq muddatli rejalashtiruvchi (long-term scheduler)** tomonidan qabul qilinadi.

### 2) Tayyor → Ishlayotgan (Dispatch / Yo'naltirish)
**Qisqa muddatli rejalashtiruvchi (short-term scheduler / dispatcher)** "Tayyor" navbatidan bitta jarayonni tanlab, unga protsessorni beradi. Shu paytda jarayon "Ishlayotgan" holatga o'tadi va uning buyruqlari bajarila boshlaydi.

### 3) Ishlayotgan → Tayyor (Timeout / Vaqt tugashi yoki Preemption)
Agar jarayonga berilgan vaqt bo'lagi (kvant) tugasa yoki undan yuqori ustuvorlikdagi jarayon paydo bo'lsa, OT joriy jarayonni protsessordan majburan uzib, "Tayyor" holatga qaytaradi. Bu mexanizm **preemption (majburiy uzish)** deb ataladi va ko'p vazifali (multitasking) tizimlar uchun asosdir.

### 4) Ishlayotgan → Kutish (I/O yoki hodisani kutish)
Jarayon kiritish-chiqarish amali (disk, tarmoq, klaviatura) yoki boshqa hodisani kutishi kerak bo'lsa, u protsessorni o'z ixtiyori bilan bo'shatib, "Kutish" holatga o'tadi. Bu **bloklash (blocking)** deb ataladi.

### 5) Kutish → Tayyor (Hodisa sodir bo'ldi / Event occurs)
Jarayon kutayotgan hodisa sodir bo'lganda (masalan, disk ma'lumotni qaytardi), u "Kutish" holatdan to'g'ridan-to'g'ri "Ishlayotgan" emas, balki **"Tayyor" holatga** o'tadi. Sababi — protsessor o'sha paytda band bo'lishi mumkin, shuning uchun jarayon yana navbatga turadi.

### 6) Ishlayotgan → Tugatilgan (Exit / Tugash)
Jarayon barcha buyruqlarni bajarib bo'lganda yoki to'xtatilganda, u "Ishlayotgan" holatdan "Tugatilgan" holatga o'tadi. Resurslar bo'shatiladi va PCB o'chiriladi.

### O'tishlar jadvali (umumlashtirilgan)

| № | O'tish | Sababi | Kim amalga oshiradi |
|---|--------|--------|---------------------|
| 1 | New → Ready | Resurslar tayyor, jarayon qabul qilindi | Long-term scheduler |
| 2 | Ready → Running | Protsessor bo'shadi, jarayon tanlandi | Short-term scheduler (dispatcher) |
| 3 | Running → Ready | Vaqt kvanti tugadi / preemption | Timer (uzilish) |
| 4 | Running → Waiting | I/O yoki hodisa so'raldi | Jarayonning o'zi (system call) |
| 5 | Waiting → Ready | Kutilgan hodisa sodir bo'ldi | I/O qurilmasi / OT |
| 6 | Running → Terminated | Ish tugadi yoki to'xtatildi | Jarayon yoki OT |

**Diqqat:** Diagrammada **mumkin bo'lmagan** o'tishlar ham bor. Masalan:
- "Tayyor" holatdan to'g'ridan-to'g'ri "Kutish" holatga o'tib bo'lmaydi (chunki kutish faqat bajarilish vaqtida yuzaga keladi);
- "Kutish" holatdan to'g'ridan-to'g'ri "Ishlayotgan" holatga o'tib bo'lmaydi (avval "Tayyor" orqali o'tish shart).

## 3.3. Ikki va uch holatli modellar

Beshta holatli model — eng keng tarqalgan, lekin yagona model emas. O'qitishda soddaroq modellar ham qo'llaniladi:

**Ikki holatli model:** Eng oddiy model. Jarayon faqat ikki holatda bo'ladi: **Ishlayotgan (Running)** va **Ishlamayotgan (Not Running)**. Bu model haqiqiy tizimlar uchun juda sodda, chunki "Ishlamayotgan" holatdagi jarayonlarning bir qismi protsessorni kutyapti, bir qismi esa I/O ni — ularni farqlay olmaydi.

**Uch holatli model:** Bu modelda "Ishlamayotgan" holat ikkiga bo'linadi: **Tayyor (Ready)** va **Bloklangan (Blocked)**. Holatlar: Running, Ready, Blocked. Bu model jarayonlar boshqaruvini ancha aniqroq tasvirlaydi.

**Besh holatli model:** Yuqoridagiga **Yangi (New)** va **Tugatilgan (Terminated)** holatlari qo'shiladi. Bu bizning mustaqil ishimizning asosiy modeli hisoblanadi.

**Etti holatli model:** Zamonaviy tizimlarda xotira yetishmaganda jarayonlar diskka ko'chiriladi (**swapping**). Shu sababli yana ikkita holat qo'shiladi: **Ready-Suspended** (tayyor, lekin diskda) va **Blocked-Suspended** (bloklangan va diskda).

| Model | Holatlar soni | Holatlar |
|-------|---------------|----------|
| Ikki holatli | 2 | Running, Not-Running |
| Uch holatli | 3 | Running, Ready, Blocked |
| **Besh holatli** | **5** | **New, Ready, Running, Waiting, Terminated** |
| Etti holatli | 7 | + Ready-Suspended, Blocked-Suspended |

<div style="page-break-after: always;"></div>



# IV BOB. JARAYONNI BOSHQARISH MEXANIZMLARI

## 4.1. Kontekstni almashtirish (Context Switch)

Jarayon bir holatdan ikkinchisiga o'tganda, ayniqsa protsessor bir jarayondan boshqasiga o'tkazilganda, **kontekstni almashtirish (context switch)** amali bajariladi.

**Kontekst (context)** — bu jarayonning protsessordagi joriy holati, ya'ni barcha registrlar qiymatlari, dastur hisoblagichi (PC), stek ko'rsatkichi va boshqa ma'lumotlardir. Bu ma'lumotlar jarayonning PCB sida saqlanadi.

Kontekstni almashtirish ikki bosqichdan iborat:
1. **Saqlash (save):** Joriy ishlayotgan jarayonning konteksti (registrlar, PC va h.k.) uning PCB siga saqlanadi.
2. **Tiklash (restore):** Keyingi bajariladigan jarayonning konteksti uning PCB sidan o'qib olinib, protsessor registrlariga yuklanadi.

```
   Jarayon A                  OT (yadro)               Jarayon B
   (Running)                                           (Ready)
      │                          │                        │
      │  ── uzilish/system call ─►                        │
      │                          │                        │
   [to'xtadi]            A ning kontekstini               │
                         PCB_A ga SAQLASH                  │
                                 │                         │
                         B ning kontekstini                │
                         PCB_B dan TIKLASH                  │
                                 │                         │
      │                          ──── ishga tushirish ───► │
      │                          │                     [ishlamoqda]
   (Ready)                                              (Running)
```

**Muhim:** Kontekstni almashtirish — bu **qo'shimcha yuk (overhead)**. Bu amal davomida protsessor foydali ish bajarmaydi, faqat holatlarni saqlash va tiklash bilan band bo'ladi. Shu sababli operatsion tizimlar uni iloji boricha tez va kam bajarishga harakat qiladi. Almashinuvlar juda tez-tez bo'lsa, tizim samaradorligi pasayadi — bu hodisa ba'zan **"thrashing"** ga olib kelishi mumkin.

## 4.2. Rejalashtirish (Scheduling) va navbatlar

**Rejalashtirish (scheduling)** — bu protsessor vaqtini jarayonlar o'rtasida adolatli va samarali taqsimlash jarayonidir. Buni amalga oshiruvchi OT komponenti **rejalashtiruvchi (scheduler)** deb ataladi.

### Rejalashtiruvchilarning turlari

| Turi | Vazifasi | Chastotasi |
|------|----------|------------|
| **Uzoq muddatli** (Long-term) | Qaysi jarayonlar xotiraga qabul qilinishini hal qiladi (New → Ready) | Kam (sekin) |
| **O'rta muddatli** (Medium-term) | Jarayonlarni diskka ko'chirish/qaytarish (swapping) | O'rtacha |
| **Qisqa muddatli** (Short-term) | Qaysi "Tayyor" jarayon protsessorga olinishini hal qiladi (Ready → Running) | Ko'p (juda tez) |

### Asosiy navbatlar (queues)

Operatsion tizim jarayonlarni boshqarish uchun bir nechta navbatdan foydalanadi:
- **Job Queue (ishlar navbati):** tizimdagi barcha jarayonlar;
- **Ready Queue (tayyorlik navbati):** xotiradagi, protsessorni kutayotgan jarayonlar;
- **Device/Waiting Queue (qurilma navbati):** muayyan I/O qurilmasini kutayotgan jarayonlar.

### Rejalashtirish algoritmlari

Eng keng tarqalgan algoritmlar:

| Algoritm | Tavsifi | Afzalligi / Kamchiligi |
|----------|---------|------------------------|
| **FCFS** | Kim oldin kelsa, o'sha xizmat oladi | Sodda, lekin uzun jarayonlar navbatni to'sib qo'yadi |
| **SJF** | Eng qisqa jarayon birinchi | Optimal o'rtacha kutish, lekin vaqtni oldindan bilish qiyin |
| **Priority** | Ustuvorlik bo'yicha | Muhim ishlar tez, lekin "ochlik" (starvation) muammosi |
| **Round Robin (RR)** | Har kimga teng vaqt kvanti | Adolatli, interaktiv tizimlar uchun ideal |
| **Multilevel Queue** | Bir nechta navbat darajalari | Murakkab, lekin moslashuvchan |

### Preemptive va Non-preemptive rejalashtirish

- **Preemptive (majburiy uzuvchi):** OT ishlayotgan jarayonni majburan to'xtatib, protsessorni boshqasiga berishi mumkin (masalan, Round Robin). Bu Running → Ready o'tishini ta'minlaydi.
- **Non-preemptive (uzmaydigan):** jarayon o'zi protsessorni bo'shatmaguncha (tugaguncha yoki I/O ga ketguncha) ishlaydi (masalan, FCFS).

Zamonaviy operatsion tizimlar (Windows, Linux, macOS) asosan **preemptive** rejalashtirishdan foydalanadi, chunki bu interaktivlik va adolatlilikni ta'minlaydi.

<div style="page-break-after: always;"></div>



# V BOB. AMALIY MISOLLAR VA MODELLASHTIRISH

## 5.1. Hayotiy va texnik misollar

Jarayonning hayot aylanishini yaxshiroq tushunish uchun bir nechta amaliy misol ko'rib chiqamiz.

### Misol 1: Matn faylini ochish (Notepad)

Foydalanuvchi matn muharririda fayl ochmoqchi bo'lsin. Jarayon quyidagi holatlardan o'tadi:

```
1. YANGI:        Foydalanuvchi "Ochish" tugmasini bosdi -> jarayon yaratildi.
2. TAYYOR:       Resurslar tayyor, jarayon navbatga qo'yildi.
3. ISHLAYOTGAN:  Protsessor jarayonni bajara boshladi.
4. KUTISH:       Jarayon diskdan faylni o'qishni so'radi (I/O).
                 Disk sekin ishlagani uchun jarayon kutadi.
5. TAYYOR:       Fayl diskdan o'qildi -> jarayon yana navbatga.
6. ISHLAYOTGAN:  Protsessor faylni ekranga chiqaradi.
7. TUGATILGAN:   Fayl ko'rsatildi, ish tugadi (yoki dastur yopildi).
```

Bu misolda jarayon **ikki marta** "Ishlayotgan" holatga kirgani diqqatga sazovor — chunki o'rtada I/O kutish (KUTISH holati) bo'lib o'tdi.

### Misol 2: Restoran oshxonasi (hayotiy analogiya)

Jarayon holatlarini restoran oshxonasiga qiyoslash mumkin:
- **Yangi** — buyurtma qabul qilindi, lekin hali oshpazga berilmadi;
- **Tayyor** — buyurtma oshpaz oldida navbatda turibdi;
- **Ishlayotgan** — oshpaz aynan shu taomni tayyorlamoqda;
- **Kutish** — taom pechda pishyapti, oshpaz boshqa ish bilan band;
- **Tugatilgan** — taom tayyor, mijozga berildi.

Bitta oshpaz (protsessor) bir vaqtning o'zida faqat bitta taom (jarayon) ustida faol ishlaydi, qolganlari navbatda yoki pechda kutadi.

### Misol 3: Linux/Unix da holatlar belgilari

Haqiqiy operatsion tizimlarda jarayon holatlari maxsus harflar bilan belgilanadi. `ps` buyrug'i orqali ko'rish mumkin:

| Belgi | Holat | Bizning modeldagi mosligi |
|-------|-------|---------------------------|
| `R` | Running yoki Runnable | Ishlayotgan / Tayyor |
| `S` | Interruptible Sleep | Kutish (yumshoq) |
| `D` | Uninterruptible Sleep | Kutish (qattiq, I/O) |
| `T` | Stopped | To'xtatilgan |
| `Z` | Zombie | Tugatilgan (natija o'qilmagan) |

## 5.2. Soxta kod (pseudocode) orqali modellashtirish

Jarayonning holatlar o'rtasidagi o'tishini soddalashtirilgan soxta kod (pseudocode) yordamida quyidagicha modellashtirish mumkin:

```pseudo
// Jarayon holatlari ro'yxati
HOLATLAR = { YANGI, TAYYOR, ISHLAYOTGAN, KUTISH, TUGATILGAN }

struct Jarayon {
    int   PID            // identifikator
    enum  holat          // joriy holat
    int   dastur_hisoblagich
    ...   registrlar
}

// Asosiy hayot aylanishi simulyatsiyasi
funksiya jarayonni_boshqarish(Jarayon p):

    p.holat = YANGI
    agar (resurslar_yetarli()):
        p.holat = TAYYOR
        ready_queue.qoshish(p)

    takrorlash (p.holat != TUGATILGAN):

        agar (p.holat == TAYYOR va protsessor_bosh()):
            p.holat = ISHLAYOTGAN          // dispatch
            kontekstni_tikla(p)

        agar (p.holat == ISHLAYOTGAN):
            buyruq = navbatdagi_buyruq(p)

            tanlov (buyruq):
                holat "I/O_sorovi":
                    kontekstni_saqla(p)
                    p.holat = KUTISH        // bloklash
                    waiting_queue.qoshish(p)

                holat "vaqt_tugadi":
                    kontekstni_saqla(p)
                    p.holat = TAYYOR        // preemption
                    ready_queue.qoshish(p)

                holat "exit":
                    p.holat = TUGATILGAN    // tugash
                    resurslarni_boshat(p)

        agar (p.holat == KUTISH va hodisa_sodir_boldi()):
            p.holat = TAYYOR                // Kutish -> Tayyor
            ready_queue.qoshish(p)

    PCB_ni_ochir(p)
    qaytar
```

Ushbu soxta kod jarayonning beshta holati va ular orasidagi barcha asosiy o'tishlarni (admit, dispatch, I/O wait, timeout, event, exit) aks ettiradi. U real operatsion tizim yadrosidagi jarayon boshqaruvi mantig'ining soddalashtirilgan modelidir.

<div style="page-break-after: always;"></div>

---

# XULOSA

Ushbu mustaqil ishda **operatsion tizimlarda jarayonning hayot aylanishi** mavzusi sxema yordamida batafsil o'rganildi. Bajarilgan ish yakunida quyidagi xulosalarga kelindi:

1. **Jarayon** — bu bajarilish jarayonidagi dastur bo'lib, u operatsion tizimning resurslarni boshqarishdagi asosiy birligi hisoblanadi. Dastur passiv (diskda), jarayon esa aktiv (xotirada) tushuncha ekanligi aniqlandi.

2. Har bir jarayon o'z hayoti davomida **beshta asosiy holatdan** o'tadi: **Yangi (New) → Tayyor (Ready) → Ishlayotgan (Running) → Kutish (Waiting) → Tugatilgan (Terminated)**. Bu holatlar jarayonning to'liq hayot aylanishini tashkil etadi.

3. Holatlar orasidagi **o'tishlar (transitions)** qat'iy qoidalarga bo'ysunadi. Masalan, jarayon "Kutish" holatidan to'g'ridan-to'g'ri "Ishlayotgan" holatga o'ta olmaydi — u albatta "Tayyor" holatdan o'tishi shart. Bu mantiq tizimning adolatli va barqaror ishlashini ta'minlaydi.

4. Jarayonni boshqarishda **PCB (boshqaruv bloki)**, **kontekstni almashtirish** va **rejalashtirish** mexanizmlari markaziy o'rin tutadi. Kontekst almashinuvi tizimga ko'p vazifani (multitasking) amalga oshirish imkonini beradi, ammo u qo'shimcha yuk (overhead) keltirib chiqaradi.

5. Holatlar modeli sodda (ikki holatli) dan murakkab (etti holatli) gacha turlanadi. Bizning ishimizda asos qilib olingan **besh holatli model** o'quv va amaliy maqsadlar uchun eng qulay va keng tarqalgan modeldir.

Jarayonlar nazariyasini va ularning hayot aylanishini tushunish — zamonaviy operatsion tizimlar, server texnologiyalari va dasturlash sohasida ishlashning poydevoridir. Bu bilim dasturchilarga samarali, barqaror va resurslardan oqilona foydalanadigan dasturlar yaratishda yordam beradi.

---

# FOYDALANILGAN ADABIYOTLAR

1. Silberschatz A., Galvin P. B., Gagne G. **"Operating System Concepts"**, 10th Edition. — John Wiley & Sons, 2018.

2. Tanenbaum A. S., Bos H. **"Modern Operating Systems"**, 4th Edition. — Pearson, 2015.

3. Stallings W. **"Operating Systems: Internals and Design Principles"**, 9th Edition. — Pearson, 2018.

4. Arpaci-Dusseau R. H., Arpaci-Dusseau A. C. **"Operating Systems: Three Easy Pieces"**. — Arpaci-Dusseau Books, 2018.

5. S. Tursunov, A. Mirzayev. **"Operatsion tizimlar"** (o'quv qo'llanma). — Toshkent, 2020.

6. GeeksforGeeks. *"States of a Process in Operating Systems"*. — https://www.geeksforgeeks.org/states-of-a-process-in-operating-systems/

7. JavaTpoint. *"Process Life Cycle / Process States in OS"*. — https://www.javatpoint.com/os-process-states

---

<div align="center">

**\* \* \***

*Mustaqil ish yakunlandi*

</div>
