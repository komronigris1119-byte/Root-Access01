# -*- coding: utf-8 -*-
"""
"Qurilish kompaniyasi web saytini yaratish" mavzusidagi loyiha ishi matni.
build_docx.py modulidagi yordamchi funksiyalar yordamida hujjat tanasini to'ldiradi.
"""
from build_docx import (
    body, center, right, left, h1, h2, h3, bullet, numbered,
    pagebreak, spacer, code_line, caption, table, dotline, img_box,
)


def fill():
    # ====================================================================
    # TITUL VARAQ
    # ====================================================================
    center("O\u2018ZBEKISTON RESPUBLIKASI", bold=True, size=28)
    center("OLIY TA\u2019LIM, FAN VA INNOVATSIYALAR VAZIRLIGI", bold=True, size=28)
    center("FARG\u2018ONA DAVLAT TEXNIKA UNIVERSITETI", bold=True, size=28)
    center("\u201cDASTURIY INJINIRING VA KIBERXAVFSIZLIK\u201d FAKULTETI", bold=True, size=28)
    spacer(1)
    center("___________________________________________________________", size=24, after=0)
    center("___________________________________________________________", size=24, after=200)
    spacer(2)
    center("\u201cQURILISH KOMPANIYASI WEB SAYTINI YARATISH\u201d", bold=True, size=32, after=60)
    center("mavzusidagi", italic=True, size=28, after=200)
    center("INDIVIDUAL LOYIHA ISHI", bold=True, size=32, after=300)
    spacer(2)
    left("Bajardi: ___________ guruh talabasi", first_indent=2800, after=60)
    left("Juraboyev Komronbek", bold=True, first_indent=2800, after=200)
    left("Rahbar: __________ _______________________", first_indent=2800, after=60)
    left("Qabul qildi: ______ ______________________", first_indent=2800, after=200)
    spacer(2)
    center("____________________________   ____________________________", size=24, after=300)
    spacer(3)
    center("Farg\u2018ona \u2013 2025 y", bold=True, size=28)
    pagebreak()

    # ====================================================================
    # KAFEDRA TASDIG'I / TOPSHIRIQ (INDIVIDUAL LOYIHA ISHI)
    # ====================================================================
    center("\u201cDasturiy injiniring va kiberxavfsizlik\u201d kafedrasi mudiri: ________  _________ O.Porubay", size=24, after=60)
    center("\u201c____\u201d __________ 2025 y", size=24, after=200)
    spacer(1)
    center("guruh ____________ talabasi _____________________________________________", size=24, after=200)
    center("INDIVIDUAL LOYIHA ISHI", bold=True, size=30, after=200)
    body("1. Qurilish kompaniyasi web saytini yaratish ____________________________________ "
         "_______________________________________________________________________________ "
         "______________________________________________ mavzusidagi topshiriq")
    body("2. Dastlabki ma\u2019lumotlar ____________________________________________________ "
         "_______________________________________________________________________________ "
         "______________________________________________________________________________")
    body("3. Foydalanilgan materiallar _________________________________________________ "
         "_______________________________________________________________________________ "
         "______________________________________________________________________________")
    body("4. Kompyuterda bajarilgan qismining bayoni ___________________________________ "
         "_______________________________________________________________________________")
    numbered("1)", "_______________________________________________________________")
    numbered("2)", "_______________________________________________________________")
    numbered("3)", "_______________________________________________________________")
    body("5. Tushuntirish qismining mazmuni ___________________________________________ "
         "_______________________________________________________________________________")
    body("6. Qo\u2018shimcha vazifa va ko\u2018rsatma ____________________________________________ "
         "_______________________________________________________________________________")
    body("7. Loyiha ishini topshirish muddati __________________________________________")
    spacer(1)
    left("Tushuntirish xati", bold=True, after=40)
    left("Himoyasi", bold=True, after=120)
    left("Rahbar _______________________   ____________________", after=40)
    left("                          (imzo)                               (sana)", size=22, after=120)
    left("Talaba _______________________   ____________________", after=40)
    left("                          (imzo)                               (sana)", size=22, after=120)
    pagebreak()

    # ====================================================================
    # TOPSHIRIQ VARAQASI
    # ====================================================================
    center("Topshiriq varaqasi", bold=True, size=30, after=200)
    body("Talaba: ______________________________________________________________")
    center("(familiyasi, ismi, guruhi)", size=22, after=120)
    body("Mavzu: Qurilish kompaniyasi web saytini yaratish")
    center("(mavzu nomi)", size=22, after=120)
    h3("Vazifalar:")
    numbered("1.", "Qurilish kompaniyasi faoliyatini va web sayt talablarini o\u2018rganish.")
    numbered("2.", "Web sayt arxitekturasi, ma\u2019lumotlar bazasi modeli va interfeysini loyihalash.")
    numbered("3.", "Saytni amalda ishlab chiqish, xavfsizligini ta\u2019minlash va hujjatlashtirish.")
    spacer(1)
    h3("Bajarish grafigi:")
    table(
        rows=[
            ["\u2116", "Ish nomi", "Muddat (hafta)"],
            ["1.", "Loyiha ishi mavzusini olish", "1-hafta"],
            ["2.", "Loyiha ishi topshiriq varag\u2018i", "1-hafta"],
            ["3.", "Mavzu bo\u2018yicha adabiyotlar bilan tanishish va kirish qismini yozish", "2\u20133-hafta"],
            ["4.", "Nazariy qism tayyorlash", "4\u20136-hafta"],
            ["5.", "Tushuntirish xatini va loyiha qismini tayyorlash", "7\u20139-hafta"],
            ["6.", "Web sayt ishini ko\u2018rsatuvchi sxematik chizma va dasturiy qism", "10\u201312-hafta"],
            ["7.", "Himoya qilish", "13-hafta"],
        ],
        widths=[700, 6800, 2000],
    )
    body("Mavzuni oldim: _____________________________________________________")
    center("(sana, talaba, imzo)", size=22, after=80)
    body("Rahbar: _____________________________________________________________")
    center("(imzo, sana, familiyasi, ismi, lavozimi)", size=22, after=80)
    pagebreak()

    # ====================================================================
    # TAQRIZ
    # ====================================================================
    center("FARG\u2018ONA DAVLAT TEXNIKA UNIVERSITETI", bold=True, size=26, after=40)
    center("\u201c_________________________________________\u201d fakulteti ________ guruhi talabasi", size=24, after=40)
    center("______________________________________________________________ ning", size=24, after=40)
    center("(f.i.sh.)", size=22, after=40)
    body("\u201cQurilish kompaniyasi web saytini yaratish\u201d mavzusidagi bajarilgan "
         "individual loyiha ishiga")
    center("T A Q R I Z", bold=True, size=30, after=160)
    body("1. Ishning mazmuni ___________________________________________________________ "
         "_______________________________________________________________________________ "
         "______________________________________________________________________________")
    body("2. Ishning bo\u2018limlariga tavsif _______________________________________________ "
         "_______________________________________________________________________________")
    body("3. Ishning ijobiy tomonlari __________________________________________________ "
         "_______________________________________________________________________________ "
         "______________________________________________________________________________")
    body("4. Ishning salbiy tomonlari __________________________________________________ "
         "_______________________________________________________________________________")
    body("Xulosalar ___________________________________________________________________ "
         "_______________________________________________________________________________ "
         "______________________________________________________________________________")
    spacer(1)
    body("Taqrizchi _________ _____________________________________________ _______")
    center("(imzo, familiyasi, ismi, sharifi)", size=22, after=80)
    right("\u00ab___\u00bb _____________________ 2025 yil.")
    pagebreak()

    # ====================================================================
    # MUNDARIJA
    # ====================================================================
    center("MUNDARIJA", bold=True, size=30, after=200)
    dotline("KIRISH", 4)
    spacer(0)
    left("I. NAZARIY QISM", bold=True, after=60)
    dotline("1.1. Qurilish sohasining hozirgi holati va raqamlashtirish zarurati", 6)
    dotline("1.2. Qurilish kompaniyasi web saytining vazifalari va funksional imkoniyatlari", 11)
    dotline("1.3. Web dizayn, UX/UI tamoyillari va foydalanuvchi tajribasi", 17)
    dotline("1.4. Xorijiy va mahalliy qurilish kompaniyalari web saytlari tahlili", 20)
    left("II. LOYIHA QISMI", bold=True, after=60)
    dotline("2.1. Web sayt arxitekturasi va texnik tuzilma", 23)
    dotline("2.2. Ma\u2019lumotlar bazasi modeli va funksional imkoniyatlar", 34)
    dotline("2.3. Xavfsizlik va foydalanuvchi ma\u2019lumotlarini himoyalash", 41)
    dotline("2.4. Web saytning amaliy qismi va asosiy modullari", 44)
    dotline("2.5. Saytni qidiruv tizimlarida ilgari surish (SEO) va onlayn marketing", 48)
    dotline("2.6. Texnik talablar, testlash va loyihaning iqtisodiy samaradorligi", 51)
    dotline("III. XULOSA", 55)
    dotline("IV. FOYDALANILGAN ADABIYOTLAR", 58)
    dotline("V. ILOVA", 60)
    pagebreak()

    # ====================================================================
    # KIRISH
    # ====================================================================
    center("KIRISH", bold=True, size=30, after=200)
    body("Hozirgi zamon raqamli texnologiyalar jamiyat hayotining barcha sohalarini "
         "qamrab olmoqda. Savdo-sotiq, ta\u2019lim, sog\u2018liqni saqlash, transport, "
         "moliya va, albatta, qurilish sohasi ham raqamlashtirish jarayonidan o\u2018tmoqda. "
         "Qurilish \u2014 har qanday davlat iqtisodiyotining lokomotivi hisoblanadi, chunki u "
         "ish o\u2018rinlari yaratadi, infratuzilmani rivojlantiradi va aholining turmush "
         "darajasiga bevosita ta\u2019sir ko\u2018rsatadi. An\u2019anaviy ravishda qurilish "
         "kompaniyalari o\u2018z xizmatlarini og\u2018zaki tavsiyalar, bosma reklama va "
         "ko\u2018rgazmalar orqali targ\u2018ib qilib kelgan. Biroq zamonaviy mijoz avval "
         "internetdan qidiradi: kompaniyaning portfoliosini, narxlarini, mijozlar "
         "fikrlarini va ishonchliligini onlayn tarzda baholaydi.")
    body("Aynan shu sababli qurilish kompaniyasi uchun professional web sayt bugungi "
         "kunda hashamat emas, balki zaruratga aylandi. Web sayt kompaniyaning "
         "raqamli yuzi bo\u2018lib, u potensial mijozlar bilan birinchi aloqa nuqtasi "
         "vazifasini bajaradi. Yaxshi ishlab chiqilgan sayt orqali kompaniya o\u2018zining "
         "amalga oshirgan loyihalarini namoyish etadi, xizmatlari haqida batafsil "
         "ma\u2019lumot beradi, mijozlardan onlayn buyurtma va so\u2018rovlar qabul qiladi "
         "hamda brendga bo\u2018lgan ishonchni mustahkamlaydi.")
    body("O\u2018zbekistonda qurilish sohasi so\u2018nggi yillarda jadal sur\u2019atlar bilan "
         "rivojlanmoqda. Turar-joy majmualari, biznes markazlari, savdo va ofis "
         "binolari, sanoat obyektlari va yo\u2018l-transport infratuzilmasi qurilishi keng "
         "ko\u2018lamda olib borilmoqda. Ushbu o\u2018sish bilan bir qatorda qurilish "
         "bozorida raqobat ham kuchaymoqda. Mijoz uchun kurashda esa kompaniyaning "
         "onlayn mavjudligi, ya\u2019ni zamonaviy, ishonchli va qulay web sayti hal "
         "qiluvchi omilga aylanmoqda.")
    body("O\u2018zbekiston internet auditoriyasi 2024-yil oxiriga kelib 30 millionga "
         "yaqinlashdi, bu esa aholining katta qismini tashkil etadi. Mobil internet "
         "va smartfon foydalanuvchilari soni yildan yilga ortib bormoqda. Bu "
         "ko\u2018rsatkichlar qurilish sohasidagi kompaniyalar uchun onlayn marketing va "
         "raqamli xizmatlar bo\u2018yicha keng imkoniyatlar yaratadi. Mijozlar uy yoki ofis "
         "qurdirishdan oldin bir nechta kompaniyaning saytini taqqoslab, eng "
         "ishonchli va sifatli xizmat taklif etuvchini tanlaydi.")
    body("Ushbu loyiha ishining maqsadi \u2014 qurilish kompaniyasi uchun zamonaviy, "
         "responsive va funksional jihatdan boy web saytni loyihalash va ishlab "
         "chiqishdir. Sayt kompaniyaning xizmatlari, amalga oshirilgan loyihalari "
         "(portfolio), jamoasi, yangiliklari hamda mijozlar bilan aloqa kanallarini "
         "o\u2018z ichiga oladi. Bundan tashqari, saytda onlayn narx hisoblash "
         "kalkulyatori, buyurtma berish formasi, mijozlar bilan onlayn maslahatlashuv "
         "va kompaniya faoliyatini boshqarish uchun administrator paneli ko\u2018zda "
         "tutilgan.")
    body("Loyiha ishining dolzarbligi quyidagilarda namoyon bo\u2018ladi: birinchidan, "
         "qurilish kompaniyasining bozordagi raqobatbardoshligini oshirish; "
         "ikkinchidan, mijozlar bilan o\u2018zaro aloqani avtomatlashtirish va "
         "soddalashtirish; uchinchidan, kompaniya xizmatlari va loyihalari haqidagi "
         "ma\u2019lumotlarni shaffof va ochiq tarzda taqdim etish; to\u2018rtinchidan, "
         "marketing xarajatlarini optimallashtirib, kengroq auditoriyaga chiqish.")
    body("Loyiha ishi tarkibiy jihatdan ikkita asosiy qismdan iborat. Nazariy qismda "
         "qurilish sohasining raqamlashtirish zarurati, qurilish kompaniyasi web "
         "saytining vazifalari va funksional imkoniyatlari hamda web dizayn va "
         "foydalanuvchi tajribasi tamoyillari ko\u2018rib chiqiladi. Loyiha qismida esa "
         "saytning texnik arxitekturasi, ma\u2019lumotlar bazasi modeli, xavfsizlik "
         "choralari va amaliy ishlab chiqilishi batafsil yoritiladi. Ishning yakunida "
         "xulosalar, foydalanilgan adabiyotlar ro\u2018yxati va dasturiy kod namunalari "
         "ilova qilinadi.")
    body("Loyihada zamonaviy veb-texnologiyalar \u2014 HTML5, CSS3, JavaScript, React.js "
         "va Next.js (frontend uchun), Node.js, Express.js yoki Laravel (backend "
         "uchun), PostgreSQL yoki MySQL (ma\u2019lumotlar bazasi uchun) hamda bulutli "
         "xizmatlar va xavfsizlik mexanizmlaridan foydalanish ko\u2018zda tutilgan. "
         "Mazkur yondashuv saytning tezkor, xavfsiz, kengaytiriladigan va barcha "
         "qurilmalarda qulay ishlashini ta\u2019minlaydi.")
    h3("Loyiha ishining maqsadi:")
    body("Qurilish kompaniyasi uchun zamonaviy, responsive va funksional jihatdan "
         "boy web saytni loyihalash hamda ishlab chiqish; sayt orqali kompaniyaning "
         "raqobatbardoshligini oshirish va mijozlar bilan aloqani avtomatlashtirish.")
    h3("Loyiha ishining vazifalari:")
    numbered("1.", "Qurilish sohasining hozirgi holati va raqamlashtirish zaruratini "
             "o\u2018rganish.")
    numbered("2.", "Qurilish kompaniyasi web saytining vazifalari va funksional "
             "imkoniyatlarini aniqlash.")
    numbered("3.", "Web dizayn va foydalanuvchi tajribasi tamoyillarini tahlil qilish.")
    numbered("4.", "Saytning texnik arxitekturasi va ma\u2019lumotlar bazasi modelini "
             "ishlab chiqish.")
    numbered("5.", "Xavfsizlik choralarini belgilash va saytni amalda ishlab chiqish.")
    numbered("6.", "Saytni qidiruv tizimlarida ilgari surish va iqtisodiy "
             "samaradorligini baholash.")
    h3("Tadqiqot ob\u2019ekti va predmeti:")
    body("Tadqiqotning ob\u2019ekti \u2014 qurilish kompaniyasining mijozlar bilan o\u2018zaro "
         "munosabatlari va raqamli marketing jarayonlari. Tadqiqotning predmeti esa \u2014 "
         "qurilish kompaniyasi uchun web sayt yaratishning texnologik, dizayn va "
         "funksional jihatlari hisoblanadi.")
    h3("Loyiha ishining amaliy ahamiyati:")
    body("Ishning amaliy ahamiyati shundaki, ishlab chiqilgan yondashuv va sayt "
         "namunasi real qurilish kompaniyalari tomonidan o\u2018z faoliyatini "
         "raqamlashtirish, yangi mijozlar jalb qilish va bozordagi o\u2018rnini "
         "mustahkamlash uchun amalda qo\u2018llanilishi mumkin. Bundan tashqari, ish "
         "web dasturlash sohasidagi talabalar va mutaxassislar uchun metodik "
         "qo\u2018llanma vazifasini o\u2018tashi mumkin.")
    h3("Loyiha ishining tuzilishi:")
    body("Loyiha ishi kirish, ikkita asosiy bob (nazariy va loyiha qismlari), "
         "xulosa, foydalanilgan adabiyotlar ro\u2018yxati va ilovadan iborat. Nazariy "
         "qism uch bo\u2018limni, loyiha qismi esa olti bo\u2018limni o\u2018z ichiga oladi. "
         "Ishning umumiy hajmi belgilangan talablarga muvofiq tarzda shakllantirilgan.")
    pagebreak()


    # ====================================================================
    # I. NAZARIY QISM
    # ====================================================================
    h1("I. NAZARIY QISM")
    h2("1.1. Qurilish sohasining hozirgi holati va raqamlashtirish zarurati")
    body("Qurilish sohasi har qanday rivojlanayotgan iqtisodiyotning eng muhim va "
         "barqaror tarmoqlaridan biri sanaladi. U nafaqat turar-joy va ishlab "
         "chiqarish obyektlarini barpo etadi, balki yo\u2018llar, ko\u2018priklar, "
         "muhandislik tarmoqlari va ijtimoiy infratuzilmani yaratish orqali "
         "mamlakatning umumiy rivojlanishiga hissa qo\u2018shadi. O\u2018zbekistonda "
         "so\u2018nggi o\u2018n yillik davomida qurilish sohasi sezilarli o\u2018sishni boshdan "
         "kechirdi. Davlat tomonidan olib borilgan iqtisodiy islohotlar, ipoteka "
         "kreditlash tizimining kengaytirilishi, investitsion muhitning yaxshilanishi "
         "va xususiy sektorning faollashuvi natijasida qurilish hajmi yildan yilga "
         "ortib bormoqda.")
    body("2024-yil statistik ma\u2019lumotlariga ko\u2018ra, O\u2018zbekistonda qurilish ishlari "
         "hajmi yillik 15\u201318 foiz atrofida o\u2018smoqda. Ayniqsa Toshkent shahri, "
         "Samarqand, Buxoro, Andijon, Namangan va Farg\u2018ona viloyatlarida zamonaviy "
         "turar-joy majmualari, biznes markazlari, savdo va ofis binolari, shuningdek "
         "sanoat obyektlari qurilishi yuqori sur\u2019atlarda davom etmoqda. Qurilish "
         "sohasining rivojlanishi bilan birga, ushbu bozorda faoliyat yurituvchi "
         "kompaniyalar soni ham ortib bormoqda. Bu esa kompaniyalar o\u2018rtasidagi "
         "raqobatni keskin kuchaytirmoqda.")
    body("Raqobat sharoitida qurilish kompaniyasi uchun nafaqat sifatli xizmat "
         "ko\u2018rsatish, balki o\u2018zini bozorda to\u2018g\u2018ri pozitsiyalash, mijozlar bilan "
         "samarali muloqot o\u2018rnatish va o\u2018z brendini taniqli qilish ham muhim "
         "ahamiyat kasb etadi. An\u2019anaviy marketing usullari \u2014 bosma reklama, "
         "bannerlar, televizion roliklar va og\u2018zaki tavsiyalar \u2014 hozirgi kunda "
         "yetarli emas. Zamonaviy mijoz axborotni internetdan qidiradi, kompaniyalarni "
         "onlayn taqqoslaydi va qaror qabul qilishdan oldin web sayt hamda ijtimoiy "
         "tarmoqlardagi sharhlar bilan tanishadi.")
    body("An\u2019anaviy ish yuritish usullarining bir qator kamchiliklari mavjud. "
         "Birinchidan, axborotning tarqoqligi: kompaniya haqidagi ma\u2019lumotlar turli "
         "manbalarda joylashgan bo\u2018lib, mijozga to\u2018liq tasavvur bermaydi. "
         "Ikkinchidan, aloqaning sustligi: mijoz so\u2018rovlariga javob berish ko\u2018p "
         "vaqt talab qiladi va inson omiliga bog\u2018liq. Uchinchidan, portfolioni "
         "namoyish etishning cheklanganligi: amalga oshirilgan loyihalarni keng "
         "auditoriyaga ko\u2018rsatish qiyin. To\u2018rtinchidan, narx va xizmatlar "
         "to\u2018g\u2018risida shaffoflikning yetishmasligi mijozlarda ishonchsizlik uyg\u2018otadi.")
    body("Raqamlashtirish zarurati aynan shu muammolardan kelib chiqadi. Bugungi "
         "kunda qurilish bozorining yirik qismi internet orqali ma\u2019lumot izlovchi "
         "mijozlarga tayanadi. Shu sababli kompaniya uchun yagona, professional va "
         "axborotga boy web platformaning bo\u2018lishi zamon talabidir. Raqamli platforma "
         "kompaniyaning barcha xizmatlarini bir joyda jamlaydi, portfolioni vizual "
         "tarzda namoyish etadi, mijozlar bilan tezkor muloqotni ta\u2019minlaydi va "
         "brendga bo\u2018lgan ishonchni mustahkamlaydi.")
    body("Qurilish sohasini raqamlashtirish bir necha yo\u2018nalishda namoyon bo\u2018ladi. "
         "Bularga loyihalashda BIM (Building Information Modeling) texnologiyalaridan "
         "foydalanish, qurilish jarayonlarini boshqarishda ERP tizimlari, mijozlar "
         "bilan munosabatlarni boshqarishda CRM platformalari va, eng asosiysi, "
         "kompaniyaning onlayn vakili sifatida web saytlar kiradi. Web sayt \u2014 bu "
         "raqamlashtirishning birinchi va eng ko\u2018rinarli bosqichi bo\u2018lib, u kompaniya "
         "uchun raqamli transformatsiyaning poydevorini tashkil etadi.")
    h3("An\u2019anaviy yondashuvdagi asosiy muammolar:")
    bullet("Axborotning tarqoqligi: kompaniya haqidagi ma\u2019lumotlar yagona manbada "
           "jamlanmagan, mijoz to\u2018liq tasavvurga ega bo\u2018lolmaydi.")
    bullet("Cheklangan auditoriya: bosma reklama va og\u2018zaki tavsiyalar faqat mahalliy "
           "doirada ishlaydi, keng mijozlar qatlamiga yetib bormaydi.")
    bullet("Sekin aloqa: so\u2018rovlarga javob berish va narx taklif qilish ko\u2018p vaqt "
           "talab etadi, bu esa mijozning boshqa kompaniyaga o\u2018tib ketishiga sabab bo\u2018ladi.")
    bullet("Portfolioni namoyish etishning qiyinligi: amalga oshirilgan loyihalarni "
           "sifatli rasm va video orqali ko\u2018rsatish imkoniyati cheklangan.")
    bullet("Shaffoflik yetishmasligi: narxlar, ish muddatlari va shartlar haqida aniq "
           "ma\u2019lumot bo\u2018lmasligi mijozda ishonchsizlik uyg\u2018otadi.")
    h3("Raqamlashtirish keltiradigan afzalliklar:")
    bullet("Keng auditoriya: web sayt orqali kompaniya butun mamlakat va xorijdagi "
           "potensial mijozlarga yetib boradi.")
    bullet("24/7 mavjudlik: mijoz istalgan vaqtda kompaniya xizmatlari va loyihalari "
           "bilan tanishishi, so\u2018rov qoldirishi mumkin.")
    bullet("Tezkor aloqa: onlayn forma, chat va kalkulyator orqali mijoz bir necha "
           "daqiqada javob va dastlabki narx taklifini oladi.")
    bullet("Brendni mustahkamlash: professional dizayn va boy portfolio kompaniyaning "
           "imidjini oshiradi va raqobatchilardan ajratib turadi.")
    bullet("Marketing samaradorligi: SEO va onlayn reklama orqali maqsadli "
           "auditoriyaga aniq yo\u2018naltirilgan tarzda chiqish imkoniyati paydo bo\u2018ladi.")
    body("O\u2018zbekistonda internet penetratsiyasi 2024-yilda 78 foizdan oshdi. Mobil "
         "internet trafigi umumiy trafikning katta qismini tashkil etadi, ya\u2019ni "
         "foydalanuvchilar asosan smartfon orqali internetdan foydalanadi. Bu "
         "ko\u2018rsatkich qurilish kompaniyasi web sayti uchun mobil qurilmalarga "
         "moslashtirilgan (responsive) dizaynni majburiy talabga aylantiradi. Sayt "
         "kompyuter, planshet va smartfonda bir xil darajada qulay va tez ishlashi "
         "kerak.")
    body("Xulosa qilib aytganda, qurilish sohasining raqamlashtirilishi \u2014 bu "
         "ob\u2019ektiv zaruratdir. Web sayt kompaniyaning raqamli poydevori bo\u2018lib, u "
         "raqobatbardoshlikni oshiradi, mijozlar bilan aloqani avtomatlashtiradi, "
         "marketing xarajatlarini optimallashtiradi va kompaniyaning uzoq muddatli "
         "rivojlanishiga zamin yaratadi. Keyingi bo\u2018limlarda biz qurilish kompaniyasi "
         "web saytining aniq vazifalari, funksional imkoniyatlari va texnik jihatlarini "
         "batafsil ko\u2018rib chiqamiz.")
    pagebreak()


    # --------------------------------------------------------------------
    h2("1.2. Qurilish kompaniyasi web saytining vazifalari va funksional imkoniyatlari")
    body("Qurilish kompaniyasi web sayti \u2014 bu kompaniyaning raqamli ofisi va doimiy "
         "ishlaydigan marketing vositasidir. U bir vaqtning o\u2018zida bir nechta "
         "vazifani bajaradi: kompaniyani taqdim etadi, xizmatlarini reklama qiladi, "
         "mijozlardan so\u2018rovlarni qabul qiladi va kompaniyaning ishonchliligini "
         "namoyish etadi. Saytning muvaffaqiyati uning qanchalik to\u2018g\u2018ri o\u2018ylangan "
         "funksional tuzilishiga bog\u2018liq. Quyida qurilish kompaniyasi web saytining "
         "asosiy vazifalari va funksional modullari batafsil ko\u2018rib chiqiladi.")
    h3("Bosh sahifa (Asosiy sahifa)")
    body("Bosh sahifa \u2014 saytning kirish nuqtasi bo\u2018lib, mijoz birinchi marta aynan "
         "shu yerga tushadi. Bosh sahifaning vazifasi \u2014 bir necha soniya ichida "
         "kompaniya haqida ijobiy taassurot uyg\u2018otish va mijozni saytda qolishga "
         "undash. Shu sababli bosh sahifada kompaniyaning asosiy ustunliklari, eng "
         "yaxshi loyihalari va xizmatlari aniq hamda jozibali tarzda taqdim etiladi. "
         "Odatda bosh sahifa quyidagi bloklardan iborat bo\u2018ladi:")
    bullet("Bosh banner (hero) \u2014 kompaniya shiori, asosiy taklif va yorqin chaqiruv "
           "tugmasi (\u201cBepul konsultatsiya oling\u201d yoki \u201cLoyiha buyurtma qiling\u201d).")
    bullet("Xizmatlar qisqacha sharhi \u2014 kompaniya taklif etadigan asosiy xizmatlar "
           "ikonalar va qisqa tavsiflar bilan.")
    bullet("Tanlangan loyihalar \u2014 portfolioning eng ko\u2018zga ko\u2018ringan namunalari "
           "rasm galereyasi ko\u2018rinishida.")
    bullet("Raqamlar bilan kompaniya \u2014 amalga oshirilgan loyihalar soni, tajriba "
           "yillari, mamnun mijozlar va jamoa a\u2019zolari soni.")
    bullet("Mijozlar fikrlari (testimonials) va hamkorlar logotiplari \u2014 ishonchni "
           "oshiruvchi ijtimoiy dalil.")
    body("Bosh sahifa kompaniyaning vizual identifikatsiyasini (logotip, ranglar, "
         "shriftlar) to\u2018liq aks ettirishi va professional taassurot qoldirishi kerak. "
         "Bu sahifaning yuklanish tezligi alohida ahamiyatga ega, chunki sekin "
         "yuklanadigan sayt mijozlarning katta qismini yo\u2018qotishga olib keladi.")
    h3("Xizmatlar bo\u2018limi")
    body("Xizmatlar bo\u2018limi qurilish kompaniyasi taklif etadigan barcha xizmatlarni "
         "tizimli tarzda taqdim etadi. Har bir xizmat alohida sahifaga ega bo\u2018lib, "
         "unda xizmatning batafsil tavsifi, bosqichlari, afzalliklari va namunaviy "
         "loyihalari keltiriladi. Qurilish kompaniyasining odatiy xizmatlari quyidagilar:")
    bullet("Turar-joy qurilishi \u2014 yakka tartibdagi uylar, kottejlar va ko\u2018p qavatli "
           "turar-joy majmualari.")
    bullet("Tijorat qurilishi \u2014 ofis binolari, savdo markazlari, omborlar va sanoat "
           "obyektlari.")
    bullet("Ta\u2019mirlash va rekonstruksiya \u2014 mavjud binolarni qayta jihozlash va "
           "yangilash ishlari.")
    bullet("Loyihalash va dizayn \u2014 me\u2019moriy loyihalash, interyer dizayni va "
           "muhandislik hisob-kitoblari.")
    bullet("\u201cKalit ostida\u201d qurilish \u2014 loyihadan tortib topshirishgacha bo\u2018lgan "
           "to\u2018liq sikl xizmati.")
    body("Har bir xizmat sahifasida vizual materiallar (rasm va video), narx "
         "diapazoni yoki kalkulyator hamda \u201cBuyurtma berish\u201d tugmasi bo\u2018lishi "
         "maqsadga muvofiq. Bu mijozga kerakli xizmatni tezda topish va so\u2018rov "
         "qoldirish imkonini beradi.")
    h3("Portfolio (Loyihalar) bo\u2018limi")
    body("Portfolio \u2014 qurilish kompaniyasi sayti uchun eng muhim bo\u2018limlardan biri. "
         "Aynan amalga oshirilgan loyihalar kompaniyaning haqiqiy tajribasi va "
         "sifatini isbotlaydi. Portfolio bo\u2018limi har bir loyihani alohida kartochka "
         "ko\u2018rinishida taqdim etadi va loyihalarni toifalar (turar-joy, tijorat, "
         "ta\u2019mirlash) hamda holat (yakunlangan, jarayonda) bo\u2018yicha filtrlash "
         "imkonini beradi. Har bir loyiha sahifasida quyidagilar bo\u2018ladi:")
    bullet("Yuqori sifatli rasm galereyasi va, imkon bo\u2018lsa, 360\u00b0 virtual tur.")
    bullet("Loyiha tavsifi: joylashuvi, maydoni, qurilish muddati va qo\u2018llanilgan "
           "texnologiyalar.")
    bullet("Loyiha bosqichlari va \u201coldin/keyin\u201d taqqoslash rasmlari.")
    bullet("Mijoz fikri va loyihaga oid asosiy ko\u2018rsatkichlar.")
    body("Portfolio nafaqat ishonchni oshiradi, balki potensial mijozga o\u2018z loyihasi "
         "qanday natija berishi mumkinligini vizual tarzda tasavvur qilish imkonini "
         "beradi. Bu esa qaror qabul qilish jarayonini sezilarli darajada osonlashtiradi.")
    h3("Onlayn narx kalkulyatori")
    body("Qurilish kompaniyasi sayti uchun o\u2018ziga xos va juda foydali funksiya \u2014 "
         "onlayn narx kalkulyatoridir. Mijoz bir necha parametrni (qurilish turi, "
         "maydon, qavatlar soni, materiallar sinfi, tugatish darajasi) kiritib, "
         "loyihaning taxminiy narxini darhol bilib oladi. Bu funksiya mijoz uchun "
         "shaffoflikni ta\u2019minlaydi va kompaniyaga sifatli, ya\u2019ni xizmatga qiziqqan "
         "mijoz so\u2018rovlarini (lead) yig\u2018ish imkonini beradi. Kalkulyator natijasi "
         "bilan birga mijozdan aloqa ma\u2019lumotlari so\u2018raladi, shunda menejer u bilan "
         "bog\u2018lanib, aniq taklif tayyorlashi mumkin.")
    h3("Buyurtma va aloqa formalari")
    body("Sayt mijozdan so\u2018rovlarni qabul qilishi uchun bir nechta aloqa nuqtasiga "
         "ega bo\u2018lishi kerak. Bularga aloqa sahifasidagi umumiy forma, har bir xizmat "
         "sahifasidagi \u201cBuyurtma berish\u201d formasi, \u201cQayta qo\u2018ng\u2018iroq so\u2018rash\u201d "
         "tugmasi va onlayn chat kiradi. Barcha formalar sodda, qisqa va aniq bo\u2018lishi "
         "lozim \u2014 ortiqcha maydonlar mijozni cho\u2018chitadi. So\u2018rov yuborilgandan keyin "
         "mijozga avtomatik tasdiq xabari yuboriladi, menejerga esa bildirishnoma "
         "boradi.")
    h3("Kompaniya haqida va jamoa")
    body("\u201cBiz haqimizda\u201d bo\u2018limi kompaniyaning tarixi, missiyasi, qadriyatlari va "
         "yutuqlarini bayon etadi. Mijozlar ishni kimga ishonib topshirayotganlarini "
         "bilishni xohlaydi, shu sababli jamoa a\u2019zolari, ularning malakasi va "
         "sertifikatlari haqidagi ma\u2019lumot ishonchni oshiradi. Litsenziyalar, "
         "guvohnomalar va mukofotlar ham shu bo\u2018limda namoyish etiladi.")
    h3("Yangiliklar va blog")
    body("Yangiliklar va blog bo\u2018limi saytni \u201ctirik\u201d holatda saqlaydi va SEO "
         "(qidiruv tizimlari uchun optimallashtirish) nuqtai nazaridan katta foyda "
         "keltiradi. Bu yerda kompaniya o\u2018z yangiliklari, yakunlangan loyihalari, "
         "qurilish bo\u2018yicha foydali maslahatlar va soha tendensiyalari haqida maqolalar "
         "joylashtiradi. Muntazam yangilanadigan blog qidiruv tizimlarida saytning "
         "yuqori o\u2018rinlarga chiqishiga yordam beradi.")
    h3("Administrator paneli (boshqaruv tizimi)")
    body("Saytning kontentini boshqarish uchun administrator paneli (CMS \u2014 Content "
         "Management System) zarur. Panel orqali kompaniya xodimlari dasturlash "
         "bilimisiz xizmatlarni, loyihalarni, yangiliklar va narxlarni qo\u2018shishi, "
         "tahrirlashi yoki o\u2018chirishi mumkin. Bundan tashqari, panel mijoz "
         "so\u2018rovlarini ko\u2018rish, ularning holatini boshqarish va statistikani kuzatish "
         "imkonini beradi. Administrator paneli saytni mustaqil va moslashuvchan "
         "boshqarishni ta\u2019minlaydi.")
    h3("Qo\u2018shimcha funksional imkoniyatlar")
    bullet("Interaktiv xarita \u2014 kompaniya ofisi va amalga oshirilgan loyihalar "
           "joylashuvini ko\u2018rsatish.")
    bullet("Ko\u2018p tillilik \u2014 o\u2018zbek, rus va ingliz tillarida kontent taqdim etish.")
    bullet("Onlayn chat va messenjer integratsiyasi (Telegram, WhatsApp).")
    bullet("Ijtimoiy tarmoqlar bilan integratsiya va kontentni ulashish.")
    bullet("Mijozlar uchun shaxsiy kabinet \u2014 buyurtma holatini va hujjatlarni kuzatish.")
    h3("Mijozlar uchun shaxsiy kabinet")
    body("Mijozlar uchun shaxsiy kabinet \u2014 sayt funksionalligini yangi darajaga "
         "ko\u2018taruvchi imkoniyat. Buyurtma bergan mijoz o\u2018z kabineti orqali loyiha "
         "holatini bosqichma-bosqich kuzatishi, kompaniya tomonidan yuklangan "
         "hujjatlar va hisob-fakturalar bilan tanishishi, qurilish jarayonining "
         "fotohisobotlarini ko\u2018rishi va menejer bilan yozishmalar olib borishi mumkin. "
         "Bu shaffoflik mijozning kompaniyaga bo\u2018lgan ishonchini sezilarli oshiradi "
         "va uzoq muddatli hamkorlikka zamin yaratadi.")
    h3("Tez-tez beriladigan savollar (FAQ)")
    body("FAQ bo\u2018limi mijozlarning eng ko\u2018p beradigan savollariga oldindan javob "
         "berib, menejerlar yukini kamaytiradi va mijoz uchun qulaylik yaratadi. "
         "Unda qurilish muddatlari, to\u2018lov shartlari, kafolat, ishlatiladigan "
         "materiallar va hujjatlashtirish kabi mavzular yoritiladi. Yaxshi tuzilgan "
         "FAQ bo\u2018limi mijozning shubhalarini bartaraf etadi va uni so\u2018rov "
         "qoldirishga yaqinlashtiradi. Bundan tashqari, savol-javoblar qidiruv "
         "tizimlari uchun ham foydali kontent hisoblanadi.")
    body("Sanab o\u2018tilgan funksional imkoniyatlar birgalikda qurilish kompaniyasi "
         "saytini nafaqat axborot manbai, balki to\u2018laqonli marketing va savdo "
         "vositasiga aylantiradi. Keyingi bo\u2018limda biz ushbu funksiyalarni "
         "foydalanuvchi uchun qulay va jozibali tarzda taqdim etishning dizayn "
         "tamoyillarini ko\u2018rib chiqamiz.")
    pagebreak()


    # --------------------------------------------------------------------
    h2("1.3. Web dizayn, UX/UI tamoyillari va foydalanuvchi tajribasi")
    body("Web saytning muvaffaqiyati nafaqat uning funksional imkoniyatlariga, balki "
         "foydalanuvchi tajribasi (UX \u2014 User Experience) va interfeys dizayniga (UI \u2014 "
         "User Interface) ham bog\u2018liq. Eng boy funksiyaga ega sayt ham, agar u "
         "noqulay va chigal bo\u2018lsa, mijozni jalb qila olmaydi. Aksincha, sodda, aniq "
         "va estetik jihatdan yoqimli interfeys mijozning saytda qolish vaqtini "
         "uzaytiradi va uni harakatga (so\u2018rov yuborish, qo\u2018ng\u2018iroq qilish) undaydi. "
         "Qurilish kompaniyasi sayti uchun dizayn ayniqsa muhim, chunki u "
         "kompaniyaning sifat va ishonchlilik darajasini bevosita aks ettiradi.")
    h3("Foydalanuvchi tajribasi (UX) tamoyillari")
    body("UX dizayn foydalanuvchining sayt bilan o\u2018zaro aloqasini iloji boricha "
         "qulay, samarali va yoqimli qilishga qaratilgan. Yaxshi UX quyidagi "
         "tamoyillarga asoslanadi:")
    bullet("Soddalik: foydalanuvchi kerakli ma\u2019lumotga 2\u20133 klik ichida yetib borishi "
           "kerak. Ortiqcha qadamlar va chalkash navigatsiya mijozni charchatadi.")
    bullet("Aniqlik: har bir sahifa va tugmaning maqsadi tushunarli bo\u2018lishi lozim. "
           "Foydalanuvchi keyin nima qilish kerakligini o\u2018ylab qolmasligi kerak.")
    bullet("Izchillik: barcha sahifalarda dizayn elementlari, ranglar va tugmalar bir "
           "xil uslubda bo\u2018lishi foydalanuvchiga tanish muhit yaratadi.")
    bullet("Tezkor javob: sayt foydalanuvchi harakatlariga (bosish, to\u2018ldirish) darhol "
           "vizual javob berishi va yuklanish tez bo\u2018lishi kerak.")
    bullet("Xatolardan himoya: formalar foydalanuvchini xato qilishdan ogohlantirishi "
           "va tushunarli xato xabarlarini ko\u2018rsatishi lozim.")
    body("Qurilish kompaniyasi saytida UX ayniqsa konversiyaga (mijozni so\u2018rov "
         "qoldiruvchiga aylantirishga) yo\u2018naltirilgan bo\u2018lishi kerak. Chaqiruv "
         "tugmalari (CTA \u2014 Call To Action) ko\u2018zga tashlanadigan joyda, so\u2018rov "
         "formalari esa qisqa va qulay bo\u2018lishi lozim.")
    h3("Interfeys dizayni (UI) tamoyillari")
    body("UI dizayn saytning vizual ko\u2018rinishi bilan shug\u2018ullanadi \u2014 ranglar, "
         "shriftlar, tugmalar, ikonalar va elementlarning joylashuvi. Qurilish "
         "kompaniyasi sayti uchun professional va ishonchli ko\u2018rinish muhim. UI "
         "dizaynning asosiy elementlari quyidagilar:")
    h3("Rang sxemasi")
    body("Ranglar mijozda muayyan his va assotsiatsiyalarni uyg\u2018otadi. Qurilish "
         "sohasi uchun ishonch, barqarorlik va professionallikni ifodalovchi ranglar "
         "tanlanadi. Odatda ko\u2018k (ishonch va barqarorlik), kulrang (professionallik "
         "va beton/metall assotsiatsiyasi), to\u2018q sariq yoki sariq (energiya va "
         "diqqatni jalb etish) ranglari uyg\u2018unlikda qo\u2018llaniladi. Rang palitrasi "
         "kompaniyaning brend ranglariga mos bo\u2018lishi va yaxshi kontrastni "
         "ta\u2019minlashi kerak, shunda matn oson o\u2018qiladi.")
    h3("Tipografiya")
    body("Shriftlar saytning o\u2018qilishi va umumiy taassurotiga katta ta\u2019sir "
         "ko\u2018rsatadi. Zamonaviy web saytlarda Roboto, Open Sans, Montserrat, Inter "
         "kabi sans-serif shriftlar keng qo\u2018llaniladi, chunki ular ekranda yaxshi "
         "o\u2018qiladi. Sarlavhalar uchun yirikroq va qalinroq, asosiy matn uchun esa "
         "o\u2018rtacha o\u2018lchamdagi shrift ishlatiladi. Matn va fon o\u2018rtasidagi kontrast "
         "yetarli bo\u2018lishi, qatorlar orasidagi masofa qulay o\u2018qishni ta\u2019minlashi "
         "kerak.")
    h3("Vizual ierarxiya va bo\u2018sh joy")
    body("Vizual ierarxiya foydalanuvchi e\u2019tiborini eng muhim elementlarga "
         "yo\u2018naltiradi. Eng muhim ma\u2019lumot (kompaniya taklifi, CTA tugmasi) eng "
         "ko\u2018zga ko\u2018ringan joyda va yirikroq o\u2018lchamda joylashtiriladi. Bo\u2018sh joy "
         "(white space) ham dizaynning muhim elementi bo\u2018lib, u sahifani \u201cnafas "
         "olishga\u201d va elementlarni bir-biridan ajratishga yordam beradi. Ortiqcha "
         "to\u2018ldirilgan sahifa foydalanuvchini chalg\u2018itadi.")
    h3("Responsive (moslashuvchan) dizayn")
    body("Foydalanuvchilarning katta qismi saytga mobil qurilmalar orqali kirgani "
         "sababli, responsive dizayn majburiy talabdir. Sayt ekran o\u2018lchamiga qarab "
         "o\u2018z tuzilishini avtomatik moslashtiradi: kompyuterda ko\u2018p ustunli "
         "joylashuv, smartfonda esa bir ustunli, barmoq bilan qulay boshqariladigan "
         "ko\u2018rinishga o\u2018tadi. \u201cMobile-first\u201d yondashuvi \u2014 ya\u2019ni avval mobil versiya "
         "uchun dizayn qilish \u2014 zamonaviy amaliyotda eng samarali hisoblanadi. "
         "Tugmalar va interaktiv elementlar sensorli ekran uchun yetarlicha katta "
         "bo\u2018lishi kerak.")
    h3("Navigatsiya")
    body("Navigatsiya \u2014 saytda harakatlanish tizimi. U sodda va izchil bo\u2018lishi "
         "kerak. Asosiy menyu sahifaning yuqori qismida joylashadi va asosiy "
         "bo\u2018limlarni (Bosh sahifa, Xizmatlar, Loyihalar, Biz haqimizda, Aloqa) "
         "o\u2018z ichiga oladi. Mobil versiyada menyu \u201cgamburger\u201d ikonasiga yig\u2018iladi. "
         "\u201cBreadcrumbs\u201d (joriy sahifa yo\u2018lini ko\u2018rsatuvchi havolalar zanjiri) "
         "foydalanuvchiga saytdagi joyini aniqlash va orqaga qaytish imkonini beradi. "
         "Sahifaning pastki qismida (footer) qo\u2018shimcha havolalar, aloqa ma\u2019lumotlari "
         "va ijtimoiy tarmoq belgilari joylashtiriladi.")
    h3("Vizual kontent")
    body("Qurilish \u2014 vizual soha, shu sababli sifatli rasm va videolar saytning "
         "ajralmas qismidir. Yuqori sifatli, professional suratga olingan loyiha "
         "rasmlari kompaniyaning ishini eng yaxshi tarzda namoyish etadi. Video "
         "roliklar, qurilish jarayonining vaqt o\u2018tishi (timelapse) kabilar mijoz "
         "e\u2019tiborini jalb qiladi. Biroq vizual fayllar hajmi optimallashtirilishi "
         "kerak, aks holda sayt sekin yuklanadi.")
    h3("Foydalanish qulayligi va inklyuzivlik")
    body("Sayt barcha foydalanuvchilar, jumladan imkoniyati cheklangan shaxslar uchun "
         "ham qulay bo\u2018lishi kerak. Bu \u2014 inklyuziv dizayn (accessibility) tamoyili. "
         "Matn va fon o\u2018rtasidagi yetarli kontrast, rasmlar uchun muqobil matn (alt "
         "text), klaviatura orqali navigatsiya imkoniyati va aniq tuzilma inklyuzivlikni "
         "ta\u2019minlaydi. WCAG (Web Content Accessibility Guidelines) xalqaro standartlari "
         "ushbu sohada asosiy yo\u2018riqnoma hisoblanadi.")
    body("Xulosa qilib aytganda, muvaffaqiyatli qurilish kompaniyasi sayti UX va UI "
         "tamoyillarining uyg\u2018un birikmasiga asoslanadi. Sodda navigatsiya, "
         "professional rang sxemasi, o\u2018qilishi oson tipografiya, sifatli vizual "
         "kontent va to\u2018liq responsive dizayn birgalikda mijozda ijobiy taassurot "
         "uyg\u2018otadi va uni harakatga undaydi. Dizayn nafaqat go\u2018zallik, balki "
         "kompaniyaning biznes maqsadlariga xizmat qiluvchi vositadir.")
    pagebreak()

    # --------------------------------------------------------------------
    h2("1.4. Xorijiy va mahalliy qurilish kompaniyalari web saytlari tahlili")
    body("Qurilish kompaniyasi uchun samarali web sayt yaratishdan oldin mavjud "
         "bozordagi yetakchi kompaniyalarning saytlarini tahlil qilish foydalidir. "
         "Bunday tahlil eng yaxshi amaliyotlarni (best practices) aniqlash, "
         "raqobatchilarning kuchli va zaif tomonlarini baholash hamda o\u2018z loyihasini "
         "ulardan ajratib turuvchi xususiyatlarni belgilashga yordam beradi. Ushbu "
         "bo\u2018limda xorijiy va mahalliy qurilish kompaniyalari saytlarining umumiy "
         "xususiyatlari ko\u2018rib chiqiladi.")
    h3("Xorijiy kompaniyalar tajribasi")
    body("Rivojlangan mamlakatlardagi yirik qurilish va developer kompaniyalarining "
         "saytlari yuqori darajada professional ishlab chiqilgan. Ular odatda "
         "quyidagi umumiy xususiyatlarga ega: yuqori sifatli vizual kontent (professional "
         "fotosuratlar, dron orqali olingan videolar va 3D vizualizatsiyalar), keng "
         "qamrovli portfolio bo\u2018limi, interaktiv loyiha kataloglari va virtual turlar. "
         "Bundan tashqari, ushbu saytlarda mijoz uchun aniq chaqiruv tugmalari, onlayn "
         "uchrashuv belgilash imkoniyati va batafsil narx ma\u2019lumotlari taqdim etiladi. "
         "Ularning dizayni minimalistik, ammo ta\u2019sirchan bo\u2018lib, kompaniyaning "
         "ishonchliligi va tajribasini birinchi soniyalardanoq namoyish etadi.")
    body("Xorijiy saytlarning yana bir kuchli tomoni \u2014 ularning kontent marketingiga "
         "katta e\u2019tibor berishidir. Blog va maqolalar bo\u2018limida uy qurish, "
         "materiallar tanlash, energiya tejamkorligi va dizayn tendensiyalari haqida "
         "foydali kontent muntazam joylab boriladi. Bu nafaqat SEO uchun foydali, "
         "balki kompaniyani soha bo\u2018yicha ekspert sifatida pozitsiyalashga xizmat "
         "qiladi. Shuningdek, ushbu saytlar foydalanuvchi ma\u2019lumotlari va xavfsizligiga "
         "jiddiy yondashadi, GDPR kabi xalqaro standartlarga rioya qiladi.")
    h3("Mahalliy bozor holati")
    body("O\u2018zbekistondagi qurilish kompaniyalarining saytlari so\u2018nggi yillarda "
         "sezilarli rivojlandi, biroq ularning aksariyatida hali ham bir qator "
         "kamchiliklar mavjud. Ko\u2018pgina saytlar oddiy vizit-karta darajasida bo\u2018lib, "
         "faqat kompaniya nomi, telefon raqami va bir nechta rasmdan iborat. Ularda "
         "interaktiv funksiyalar (kalkulyator, onlayn so\u2018rov, filtrlanadigan "
         "portfolio) kam uchraydi. Bundan tashqari, ko\u2018plab saytlar mobil qurilmalarga "
         "to\u2018liq moslashtirilmagan va yuklanish tezligi past bo\u2018ladi. Kontent kamdan-kam "
         "yangilanadi va SEO optimizatsiyasiga deyarli e\u2019tibor berilmaydi.")
    body("Mahalliy bozorda ko\u2018p tillilik (o\u2018zbek, rus, ingliz) talabi alohida "
         "ahamiyatga ega, chunki mijozlar turli tillarda axborot izlaydi. Shuningdek, "
         "mahalliy to\u2018lov tizimlari (Payme, Click) va messenjerlar (Telegram) bilan "
         "integratsiya O\u2018zbekiston foydalanuvchilari uchun zarur. Aynan shu jihatlar "
         "mahalliy bozorga moslashtirilgan saytni xorijiy shablonlardan ajratib turadi.")
    h3("Tahlildan kelib chiqadigan xulosalar")
    body("Xorijiy va mahalliy saytlarni qiyosiy tahlil qilish natijasida ishlab "
         "chiqilayotgan loyiha uchun bir qator muhim xulosalar shakllantirildi:")
    bullet("Saytda sifatli vizual kontent va boy, filtrlanadigan portfolio bo\u2018lishi "
           "shart \u2014 bu kompaniya ishonchliligini namoyish etadi.")
    bullet("Interaktiv funksiyalar (narx kalkulyatori, onlayn so\u2018rov, chat) saytni "
           "raqobatchilardan ajratib turadi va konversiyani oshiradi.")
    bullet("To\u2018liq responsive dizayn va yuqori yuklanish tezligi majburiy talablardir.")
    bullet("Ko\u2018p tillilik hamda mahalliy to\u2018lov va messenjer integratsiyalari "
           "O\u2018zbekiston bozori uchun zarur.")
    bullet("Muntazam yangilanadigan blog va SEO optimizatsiyasi uzoq muddatli "
           "tashriflar oqimini ta\u2019minlaydi.")
    body("Mazkur xulosalar loyiha qismida ishlab chiqiladigan saytning funksional va "
         "texnik talablarini belgilashda asos bo\u2018lib xizmat qiladi. Endi keyingi "
         "bobda biz ushbu tamoyillarni amalda ro\u2018yobga chiqaruvchi texnik arxitektura "
         "va ishlab chiqish jarayonini batafsil ko\u2018rib chiqamiz.")
    pagebreak()


    # ====================================================================
    # II. LOYIHA QISMI
    # ====================================================================
    h1("II. LOYIHA QISMI")
    h2("2.1. Web sayt arxitekturasi va texnik tuzilma")
    body("Loyiha qismida qurilish kompaniyasi web saytining texnik jihatlari batafsil "
         "ko\u2018rib chiqiladi. Bu yerda saytning umumiy arxitekturasi, qo\u2018llaniladigan "
         "texnologiyalar, sahifalar tuzilishi va komponentlar o\u2018rtasidagi o\u2018zaro "
         "aloqa tahlil qilinadi. Avval saytning asosiy interfeyslari va ekran "
         "ko\u2018rinishlari tavsiflanadi, so\u2018ngra uch qavatli arxitektura va uning har "
         "bir qatlami yoritiladi.")
    img_box("(1-rasm uchun joy \u2014 bosh sahifa skrinshotini shu yerga joylashtiring)")
    caption("1-rasm. Qurilish kompaniyasi web saytining bosh sahifasi.")
    body("1-rasmda qurilish kompaniyasi web platformasining asosiy interfeysi (bosh "
         "sahifasi) aks ettirilgan. Sahifaning yuqori qismida kompaniya logotipi, "
         "navigatsiya paneli va \u201cBepul konsultatsiya\u201d chaqiruv tugmasi joylashgan. "
         "Markaziy qismda bosh banner \u2014 kompaniyaning asosiy shiori va taklifi bilan, "
         "uning ostida esa xizmatlar qisqacha sharhi va tanlangan loyihalar galereyasi "
         "joylashtirilgan. Sahifaning pastki qismida kompaniya yutuqlari raqamlarda, "
         "mijozlar fikrlari va aloqa ma\u2019lumotlari keltirilgan. Interfeys zamonaviy "
         "dizayn tamoyillariga asoslangan bo\u2018lib, foydalanuvchiga qulay va intuitiv "
         "tajriba taqdim etadi.")
    img_box("(2-rasm uchun joy \u2014 xizmatlar bo\u2018limi skrinshotini shu yerga joylashtiring)")
    caption("2-rasm. Xizmatlar bo\u2018limi va xizmat tafsilotlari sahifasi.")
    body("2-rasmda kompaniyaning xizmatlar bo\u2018limi tasvirlangan. Ushbu sahifada "
         "kompaniya taklif etadigan barcha xizmatlar kartochkalar ko\u2018rinishida "
         "namoyish etilgan. Har bir kartochkada xizmat ikonasi, nomi va qisqa "
         "tavsifi keltirilgan. Foydalanuvchi kerakli xizmatni tanlaganda, uning "
         "batafsil sahifasi ochiladi: bu yerda xizmatning bosqichlari, afzalliklari, "
         "namunaviy loyihalari va narx kalkulyatori joylashgan. Sahifa mijozga "
         "kerakli xizmat haqida to\u2018liq tasavvur beradi va so\u2018rov qoldirishni "
         "osonlashtiradi.")
    img_box("(3-rasm uchun joy \u2014 portfolio bo\u2018limi skrinshotini shu yerga joylashtiring)")
    caption("3-rasm. Portfolio (loyihalar) bo\u2018limi.")
    body("3-rasmda kompaniyaning portfolio bo\u2018limi aks ettirilgan. Ushbu sahifada "
         "amalga oshirilgan loyihalar grid (panjara) ko\u2018rinishida taqdim etilgan. "
         "Chap yoki yuqori qismda filtrlash paneli joylashgan bo\u2018lib, foydalanuvchi "
         "loyihalarni turi (turar-joy, tijorat, ta\u2019mirlash) va holati bo\u2018yicha "
         "saralashi mumkin. Har bir loyiha kartochkasida asosiy rasm, loyiha nomi, "
         "joylashuvi va qisqacha ma\u2019lumot ko\u2018rsatilgan. Kartochka bosilganda loyihaning "
         "to\u2018liq galereyasi va tavsifi bilan batafsil sahifa ochiladi.")
    img_box("(4-rasm uchun joy \u2014 administrator paneli skrinshotini shu yerga joylashtiring)")
    caption("4-rasm. Administrator paneli \u2014 kontent boshqaruvi.")
    body("4-rasmda saytning administrator paneli tasvirlangan. Ushbu panel orqali "
         "kompaniya xodimlari dasturlash bilimisiz kontentni boshqaradi. Panelda "
         "xizmatlar, loyihalar va yangiliklarni qo\u2018shish, tahrirlash va o\u2018chirish "
         "formalari, shuningdek mijoz so\u2018rovlari ro\u2018yxati va statistik ko\u2018rsatkichlar "
         "joylashgan. Interfeys ixcham va funksional bo\u2018lib, kontentni tezkor "
         "yangilash imkonini beradi.")
    h3("Umumiy arxitektura: uch qavatli model")
    body("Zamonaviy qurilish kompaniyasi web sayti uch qavatli (three-tier) "
         "arxitektura asosida quriladi. Ushbu arxitektura tizimning barqarorligini, "
         "kengaytirilishini va saqlash osonligini ta\u2019minlaydi. Har bir qatlam o\u2018z "
         "vazifalarini bajaradi va boshqa qatlamlar bilan aniq belgilangan interfeys "
         "(API) orqali bog\u2018lanadi. Bu qatlamlarni ajratish tizimni modulli qiladi: "
         "bir qatlamdagi o\u2018zgarishlar boshqalarga minimal ta\u2019sir ko\u2018rsatadi.")
    h3("1-QATLAM: TAQDIMOT QATLAMI (FRONTEND)")
    body("Taqdimot qatlami foydalanuvchi bilan bevosita o\u2018zaro ta\u2019sir qiladigan "
         "qatlam hisoblanadi. Aynan shu qatlam orqali foydalanuvchilar saytga kiradi, "
         "xizmatlar va loyihalar bilan tanishadi, so\u2018rov qoldiradi va boshqa "
         "amallarni bajaradi. Frontend foydalanuvchi brauzerida ishlaydi va serverdan "
         "olingan ma\u2019lumotlarni vizual ko\u2018rinishga keltiradi.")
    h3("Frontend texnologiyalari:")
    bullet("HTML5 \u2014 sahifalarning tuzilmasi va semantikasini yaratish uchun. Bu "
           "zamonaviy veb-standart barcha brauzerlar tomonidan qo\u2018llab-quvvatlanadi.")
    bullet("CSS3 va Tailwind CSS \u2014 stillar va dizayn uchun. CSS3 orqali sahifalar "
           "chiroyli ko\u2018rinishga keltiriladi, Tailwind CSS esa tayyor utility klasslar "
           "to\u2018plami orqali ishlab chiqishni tezlashtiradi.")
    bullet("JavaScript va React.js \u2014 dinamik va interaktiv interfeys yaratish uchun. "
           "React komponentlar asosidagi yondashuv orqali murakkab interfeyslarni "
           "qayta ishlatiladigan bloklarga ajratadi.")
    bullet("Next.js \u2014 server-side rendering (SSR) va SEO optimizatsiyasi uchun. Bu "
           "freymvork sahifalarni serverda renderlash orqali yuklanish tezligini va "
           "qidiruv tizimlaridagi ko\u2018rinishni oshiradi.")
    h3("Asosiy sahifalar:")
    bullet("Bosh sahifa (index) \u2014 saytning kirish nuqtasi, kompaniya taklifi, "
           "xizmatlar va tanlangan loyihalar qisqacha taqdim etiladi.")
    bullet("Xizmatlar sahifasi (services) \u2014 barcha xizmatlar ro\u2018yxati va har biri "
           "uchun batafsil sahifa.")
    bullet("Portfolio sahifasi (projects) \u2014 amalga oshirilgan loyihalar galereyasi va "
           "filtrlash imkoniyatlari.")
    bullet("Loyiha tafsilotlari sahifasi (project detail) \u2014 alohida loyihaning to\u2018liq "
           "rasm galereyasi, tavsifi va xususiyatlari.")
    bullet("Biz haqimizda sahifasi (about) \u2014 kompaniya tarixi, jamoasi va litsenziyalari.")
    bullet("Aloqa sahifasi (contact) \u2014 aloqa formasi, xarita va kompaniya rekvizitlari.")
    bullet("Blog sahifasi (blog) \u2014 yangiliklar va foydali maqolalar.")
    bullet("Administrator paneli (admin) \u2014 kontentni boshqarish interfeysi.")
    h3("2-QATLAM: BIZNES-LOGIKA QATLAMI (BACKEND)")
    body("Biznes-logika qatlami server qismida ishlaydigan dasturiy ta\u2019minotni o\u2018z "
         "ichiga oladi. Bu qatlam ma\u2019lumotlar bilan ishlash, autentifikatsiya, biznes "
         "qoidalarini amalga oshirish hamda frontend bilan ma\u2019lumotlar bazasi "
         "o\u2018rtasida vositachi vazifasini bajaradi. Frontend so\u2018rov yuboradi, backend "
         "uni qayta ishlaydi va kerakli javobni qaytaradi.")
    h3("Backend texnologiyalari:")
    bullet("Node.js va Express.js \u2014 JavaScript tilida yozilgan, tez ishlaydigan va "
           "ko\u2018p sonli so\u2018rovlarni samarali qayta ishlaydigan yechim.")
    bullet("Laravel (PHP) yoki Django (Python) \u2014 tayyor funksiyalarga boy muqobil "
           "freymvorklar; xavfsizlik va ma\u2019muriy panel uchun qulay.")
    bullet("RESTful API \u2014 standart HTTP metodlari (GET, POST, PUT, DELETE) orqali "
           "ma\u2019lumot almashishni ta\u2019minlovchi arxitektura.")
    bullet("JWT (JSON Web Tokens) \u2014 administrator va foydalanuvchilarni xavfsiz "
           "autentifikatsiya qilish uchun.")
    h3("Asosiy API endpointlar:")
    bullet("GET /api/services \u2014 barcha xizmatlar ro\u2018yxatini qaytaradi.")
    bullet("GET /api/projects \u2014 portfolio loyihalarini, filtrlash parametrlari bilan "
           "qaytaradi.")
    bullet("GET /api/projects/:id \u2014 ma\u2019lum bir loyihaning batafsil ma\u2019lumotlarini "
           "qaytaradi; topilmasa 404 xato kodi beriladi.")
    bullet("POST /api/requests \u2014 mijozdan kelgan so\u2018rov yoki buyurtmani qabul qiladi "
           "va saqlaydi.")
    bullet("POST /api/calculator \u2014 kalkulyator parametrlarini qabul qilib, taxminiy "
           "narxni hisoblab qaytaradi.")
    bullet("POST /api/auth/login \u2014 administrator login va parolni tekshirib, JWT "
           "token qaytaradi.")
    bullet("POST /api/news \u2014 yangi blog/yangilik maqolasini qo\u2018shadi (autentifikatsiya "
           "talab qilinadi).")
    h3("3-QATLAM: MA\u2019LUMOTLAR QATLAMI (DATABASE)")
    body("Ma\u2019lumotlar qatlami barcha ma\u2019lumotlarni saqlash va boshqarish uchun "
         "javobgardir. Bu qatlam ma\u2019lumotlar bazasi va u bilan ishlash logikasini "
         "o\u2018z ichiga oladi. Qurilish kompaniyasi sayti uchun strukturalashgan "
         "ma\u2019lumotlarni (xizmatlar, loyihalar, so\u2018rovlar) saqlash zarur bo\u2018lgani "
         "uchun relyatsion ma\u2019lumotlar bazasi (PostgreSQL yoki MySQL) maqbul "
         "tanlovdir. Bu tizimlar jadvallar, ustunlar va qatorlar orqali ma\u2019lumotlarni "
         "tartibli saqlaydi va ACID xususiyatlarini qo\u2018llab-quvvatlaydi.")
    body("Ba\u2019zi hollarda rasm va fayllarni saqlash uchun bulutli ombor (masalan, "
         "Amazon S3 yoki shunga o\u2018xshash xizmatlar) ishlatiladi, ma\u2019lumotlar bazasida "
         "esa faqat fayllarga yo\u2018l (URL) saqlanadi. Bu yondashuv bazani yengil "
         "saqlaydi va fayllarni tezkor uzatishni ta\u2019minlaydi.")
    h3("Qatlamlar o\u2018rtasidagi o\u2018zaro ta\u2019sir")
    body("Foydalanuvchi frontend orqali so\u2018rov yuboradi \u2014 masalan, narx "
         "kalkulyatorini to\u2018ldiradi va yuboradi. Brauzer ushbu so\u2018rovni HTTP orqali "
         "backend serveriga jo\u2018natadi. Backend so\u2018rovni qabul qilib, validatsiya "
         "qiladi, biznes logikasini bajaradi (narxni hisoblaydi) va kerak bo\u2018lsa "
         "ma\u2019lumotlar bazasiga murojaat qiladi. Ma\u2019lumotlar bazasi so\u2018rovni bajarib, "
         "natijani qaytaradi. Backend natijani JSON formatida frontend ga yuboradi, "
         "frontend esa bu ma\u2019lumotni foydalanuvchiga vizual ko\u2018rinishda taqdim etadi.")
    h3("Optimizatsiya va miqyoslash")
    body("Saytning tez va barqaror ishlashi uchun bir qator optimizatsiya usullari "
         "qo\u2018llaniladi. Keshlash (caching) tez-tez so\u2018raladigan ma\u2019lumotlarni "
         "vaqtinchalik xotirada saqlab, javob tezligini oshiradi. CDN (Content "
         "Delivery Network) statik fayllarni (rasm, CSS, JavaScript) foydalanuvchiga "
         "eng yaqin serverdan yetkazadi. Rasmlarni optimallashtirish va \u201clazy loading\u201d "
         "(kerak bo\u2018lganda yuklash) usullari sahifa yuklanishini tezlashtiradi. "
         "Yuqori trafik holatlarida load balancing so\u2018rovlarni bir nechta server "
         "o\u2018rtasida taqsimlaydi.")
    h3("Texnologiyalar tanlovini asoslash")
    body("Loyiha uchun texnologiyalar tanlashda ularning tezligi, hamjamiyat "
         "qo\u2018llab-quvvatlovi, xavfsizligi va kelajakdagi rivojlanish istiqbollari "
         "hisobga olinadi. Quyidagi jadvalda asosiy qatlamlar uchun mumkin bo\u2018lgan "
         "texnologik variantlar va ularning afzalliklari qiyosiy tarzda keltirilgan.")
    table(
        rows=[
            ["Qatlam", "Tanlangan texnologiya", "Asosiy afzalligi"],
            ["Frontend", "React.js + Next.js", "Komponentli yondashuv, SSR va SEO qulayligi"],
            ["Stillar", "Tailwind CSS", "Tezkor va izchil dizayn, kichik hajm"],
            ["Backend", "Node.js + Express.js", "Yuqori tezlik, yagona JS ekotizimi"],
            ["Ma\u2019lumotlar bazasi", "PostgreSQL", "Ishonchlilik, ACID, murakkab so\u2018rovlar"],
            ["Autentifikatsiya", "JWT + Bcrypt", "Xavfsiz va kengaytiriladigan sessiyalar"],
            ["Hosting", "VPS / Vercel", "Moslashuvchanlik va avtomatik masshtablash"],
        ],
        widths=[2600, 3200, 3700],
    )
    body("Jadvaldan ko\u2018rinib turibdiki, tanlangan texnologiyalar zamonaviy, ishonchli "
         "va keng qo\u2018llaniladigan yechimlardir. Ularning barchasi yagona JavaScript "
         "ekotizimida (frontend va backend) ishlashi ishlab chiqishni soddalashtiradi "
         "va jamoaning samaradorligini oshiradi. Shu bilan birga, zaruriyat tug\u2018ilsa, "
         "backend uchun Laravel (PHP) yoki Django (Python) kabi muqobillar ham "
         "qo\u2018llanilishi mumkin \u2014 arxitektura bu o\u2018zgarishlarga moslashuvchan.")
    body("Shunday qilib, uch qavatli arxitektura qurilish kompaniyasi saytining "
         "ishonchli, kengaytiriladigan va saqlash oson bo\u2018lishini ta\u2019minlaydi. Har "
         "bir qatlam o\u2018z vazifasini bajaradi va aniq interfeyslar orqali boshqalar "
         "bilan bog\u2018lanadi. Keyingi bo\u2018limda saytning ma\u2019lumotlar bazasi modeli "
         "batafsil ko\u2018rib chiqiladi.")
    pagebreak()


    # --------------------------------------------------------------------
    h2("2.2. Ma\u2019lumotlar bazasi modeli va funksional imkoniyatlar")
    body("Qurilish kompaniyasi web platformasining asosiy qismi \u2014 bu ma\u2019lumotlar "
         "bazasi bo\u2018lib, u xizmatlar, loyihalar, rasmlar, mijoz so\u2018rovlari, yangiliklar "
         "va administrator ma\u2019lumotlarini to\u2018g\u2018ri va tizimli saqlashga xizmat qiladi. "
         "Ma\u2019lumotlar bazasi to\u2018g\u2018ri loyihalanmasa, saytning ishlashi sekinlashadi, "
         "ma\u2019lumotlar chalkashadi va boshqaruv qiyinlashadi. Shu sababli to\u2018g\u2018ri "
         "tuzilgan jadvallar, ular o\u2018rtasidagi mantiqiy bog\u2018lanishlar va funksional "
         "imkoniyatlar katta ahamiyatga ega.")
    h3("Asosiy jadvallar")
    body("Admins (administratorlar) jadvali saytni boshqaruvchi xodimlarga oid "
         "ma\u2019lumotlarni saqlaydi. Unda administrator identifikatori (id), ismi, "
         "elektron pochtasi, parolning hashlangan ko\u2018rinishi, roli (bosh "
         "administrator yoki kontent menejeri) va ro\u2018yxatdan o\u2018tgan sanasi mavjud. "
         "Ushbu jadval orqali saytga kirish va kontentni boshqarish nazorat qilinadi.")
    body("Services (xizmatlar) jadvali kompaniya taklif etadigan xizmatlarni saqlaydi. "
         "Har bir xizmatda identifikator (id), nomi, qisqa tavsifi, batafsil matni, "
         "ikona yoki rasm manzili, narx diapazoni va tartib raqami bo\u2018ladi. Bu jadval "
         "xizmatlar bo\u2018limini to\u2018ldiradi.")
    body("Projects (loyihalar) jadvali portfolioning asosini tashkil etadi. Unda "
         "loyiha identifikatori (id), nomi, batafsil tavsifi, toifasi (turar-joy, "
         "tijorat, ta\u2019mirlash), joylashuvi, maydoni, qurilish muddati, holati "
         "(yakunlangan yoki jarayonda), yakunlangan sanasi va asosiy rasm manzili "
         "saqlanadi. Bu jadval saytning eng ko\u2018p ko\u2018riladigan qismlaridan birini "
         "ta\u2019minlaydi.")
    body("ProjectImages (loyiha rasmlari) jadvali har bir loyihaga bir nechta rasm "
         "biriktirish imkonini beradi. Unda rasm identifikatori (id), qaysi loyihaga "
         "tegishli ekanini ko\u2018rsatuvchi project_id, rasm manzili (URL), asosiy rasm "
         "ekanligini bildiruvchi belgi va tartib raqami bo\u2018ladi.")
    body("Requests (so\u2018rovlar) jadvali mijozlardan kelgan buyurtma va murojaatlarni "
         "saqlaydi. Unda so\u2018rov identifikatori (id), mijozning ismi, telefon raqami, "
         "elektron pochtasi, qaysi xizmatga oidligi (service_id), xabar matni, "
         "kalkulyator natijasi, holati (yangi, ko\u2018rib chiqilmoqda, yakunlangan) va "
         "yuborilgan sanasi mavjud. Bu jadval kompaniya uchun mijoz so\u2018rovlarini "
         "boshqarish vositasidir.")
    body("News (yangiliklar/blog) jadvali kompaniya yangiliklari va maqolalarini "
         "saqlaydi. Unda maqola identifikatori (id), sarlavhasi, qisqa anonsi, to\u2018liq "
         "matni, muqova rasmi, muallifi (admin_id), nashr sanasi va holati (qoralama "
         "yoki nashr etilgan) bo\u2018ladi.")
    body("Testimonials (mijozlar fikrlari) jadvali ijobiy sharhlarni saqlaydi: fikr "
         "identifikatori (id), mijoz ismi, lavozimi yoki kompaniyasi, fikr matni, "
         "rasmi va reyting bahosi. Bu jadval saytdagi ishonchni oshiruvchi bo\u2018limni "
         "to\u2018ldiradi.")
    body("Settings (sozlamalar) jadvali kompaniyaning umumiy ma\u2019lumotlarini \u2014 "
         "logotip, aloqa telefonlari, manzil, ijtimoiy tarmoq havolalari va "
         "kalkulyator koeffitsiyentlarini saqlaydi. Bu administratorga sayt "
         "parametrlarini markaziy tarzda boshqarish imkonini beradi.")
    h3("Ma\u2019lumotlar bazasi tuzilmasining umumiy ko\u2018rinishi")
    table(
        rows=[
            ["Jadval", "Asosiy maydonlar", "Vazifasi"],
            ["admins", "id, ism, email, parol_hash, rol", "Sayt boshqaruvchilari"],
            ["services", "id, nom, tavsif, ikona, narx", "Kompaniya xizmatlari"],
            ["projects", "id, nom, toifa, joylashuv, maydon, holat", "Portfolio loyihalari"],
            ["project_images", "id, project_id, url, is_primary", "Loyiha rasmlari"],
            ["requests", "id, ism, telefon, service_id, holat", "Mijoz so\u2018rovlari"],
            ["news", "id, sarlavha, matn, admin_id, sana", "Yangiliklar va blog"],
            ["testimonials", "id, mijoz, matn, reyting", "Mijozlar fikrlari"],
            ["settings", "id, kalit, qiymat", "Umumiy sozlamalar"],
        ],
        widths=[2200, 4600, 2700],
    )
    h3("Jadvallar o\u2018rtasidagi bog\u2018lanishlar")
    body("Ma\u2019lumotlar bazasidagi jadvallar o\u2018rtasida mantiqiy munosabatlar mavjud. "
         "Projects \u2192 ProjectImages munosabati 1:N (bir-ko\u2018p) ko\u2018rinishida bo\u2018lib, "
         "bitta loyihaga bir nechta rasm biriktiriladi. Services \u2192 Requests munosabati "
         "ham 1:N ko\u2018rinishda: bitta xizmatga bir nechta so\u2018rov kelishi mumkin. "
         "Admins \u2192 News munosabati 1:N bo\u2018lib, bir administrator bir nechta maqola "
         "yozishi mumkin. Bu bog\u2018lanishlar foreign key (tashqi kalit) cheklovlari "
         "orqali ta\u2019minlanadi va ma\u2019lumotlar butunligini saqlaydi.")
    h3("Ma\u2019lumotlar bazasi operatsiyalari va optimizatsiya")
    body("Ma\u2019lumotlar bazasi bilan ishlash uchun CRUD operatsiyalari amalga "
         "oshiriladi: Create (yaratish), Read (o\u2018qish), Update (yangilash) va Delete "
         "(o\u2018chirish). Masalan, administrator yangi loyiha qo\u2018shganda Create, mijoz "
         "portfolioni ko\u2018rganda Read, loyiha ma\u2019lumoti o\u2018zgartirilganda Update "
         "operatsiyasi ishlaydi. Tezlikni oshirish uchun tez-tez qidiriladigan "
         "ustunlarga (masalan, loyiha toifasi, holat, sana) indekslar qo\u2018yiladi. "
         "Foreign key cheklovlari ma\u2019lumotlar butunligini ta\u2019minlaydi, transaksiyalar "
         "esa bir nechta operatsiyani xavfsiz tarzda birgalikda bajarishni "
         "kafolatlaydi.")
    body("Umuman olganda, mazkur ma\u2019lumotlar bazasi modeli qurilish kompaniyasi "
         "saytining barcha asosiy funksiyalarini qamrab oladi. To\u2018g\u2018ri tashkil "
         "etilgan jadvallar, aniq belgilangan munosabatlar va mustahkam arxitektura "
         "saytning tezkor, ishonchli va barqaror ishlashini ta\u2019minlaydi hamda uning "
         "kelajakda kengayishiga imkon beradi.")
    pagebreak()


    # --------------------------------------------------------------------
    h2("2.3. Xavfsizlik va foydalanuvchi ma\u2019lumotlarini himoyalash")
    body("Web saytlarda xavfsizlik \u2014 eng asosiy va muhim omillardan biridir. "
         "Qurilish kompaniyasi sayti orqali mijozlar o\u2018zlarining shaxsiy "
         "ma\u2019lumotlarini, telefon raqamlarini va elektron pochta manzillarini "
         "kompaniyaga yetkazadi. Administrator paneli esa kompaniyaning butun "
         "kontentini boshqaradi. Shu bois zamonaviy veb-platforma mijoz "
         "ma\u2019lumotlarini himoya qilishi, kiberhujumlardan saqlanishi va tizimning "
         "doimiy barqaror ishlashini ta\u2019minlashi zarur.")
    h3("Autentifikatsiya va avtorizatsiya")
    body("Autentifikatsiya va avtorizatsiya mexanizmlarining ishonchli ishlashi juda "
         "muhim, ayniqsa administrator paneli uchun. Bu jarayonlarda JWT (JSON Web "
         "Tokens) tokenlar keng qo\u2018llaniladi \u2014 ular administrator sessiyalarini "
         "xavfsiz boshqaradi. Administrator parollari hech qachon ochiq matn "
         "ko\u2018rinishida saqlanmaydi, buning o\u2018rniga Bcrypt algoritmi yordamida "
         "hashlangan shaklda saqlanadi. Bcrypt parolni murakkab matematik "
         "transformatsiyadan o\u2018tkazib, uni qayta tiklab bo\u2018lmas darajada himoyalaydi. "
         "Xavfsizlikni yanada kuchaytirish maqsadida ikki bosqichli tekshiruv (2FA) "
         "joriy etilishi tavsiya etiladi.")
    h3("Ma\u2019lumotlarni shifrlash (HTTPS)")
    body("Platforma HTTPS protokoli orqali ishlashi majburiy talabdir. SSL/TLS "
         "sertifikatlari yordamida foydalanuvchi brauzeri va server o\u2018rtasidagi "
         "barcha ma\u2019lumotlar shifrlangan holda uzatiladi. Bu uchinchi shaxslar "
         "tomonidan ma\u2019lumotlarni o\u2018g\u2018irlash (man-in-the-middle hujumi) ehtimolini "
         "yo\u2018qqa chiqaradi. HTTPS shuningdek saytning qidiruv tizimlaridagi obro\u2018siga "
         "ham ijobiy ta\u2019sir ko\u2018rsatadi.")
    h3("Server tomonidagi himoya")
    body("Server tomonida SQL Injection hujumlaridan himoyalanish uchun Prepared "
         "Statements (oldindan tayyorlangan so\u2018rovlar) texnikasidan foydalaniladi. "
         "Bu usul zararli SQL kodlarining bazaga yuborilishining oldini oladi. "
         "Foydalanuvchi kiritgan barcha ma\u2019lumotlar (so\u2018rov formalari, kalkulyator) "
         "server tomonida ham qayta tekshiriladi (validatsiya), chunki faqat "
         "frontend validatsiyasiga tayanish xavfsiz emas.")
    h3("XSS va CSRF hujumlaridan himoya")
    body("XSS (Cross-Site Scripting) hujumi foydalanuvchidan kelgan zararli "
         "skriptlarning sahifaga joylashtirilishi bilan yuzaga keladi. Bundan "
         "himoyalanish uchun foydalanuvchi kiritgan barcha matnlar tozalanadi va "
         "maxsus belgilar eskeyp qilinadi. CSRF (Cross-Site Request Forgery) "
         "hujumlaridan himoya qilish uchun maxsus CSRF tokenlar qo\u2018llaniladi: ushbu "
         "token har bir muhim so\u2018rovga qo\u2018shiladi va server uni tekshiradi; token "
         "mos kelmasa, so\u2018rov rad etiladi.")
    h3("Spam va suiiste\u2019moldan himoya")
    body("So\u2018rov formalari spam va avtomatik botlardan himoyalanishi kerak. Buning "
         "uchun CAPTCHA (masalan, Google reCAPTCHA) tizimi qo\u2018llaniladi. Bundan "
         "tashqari, rate limiting (so\u2018rovlar sonini cheklash) bir IP manzildan qisqa "
         "vaqt ichida juda ko\u2018p so\u2018rov yuborilishining oldini oladi. Bu DDoS "
         "hujumlari va spamga qarshi himoyani kuchaytiradi.")
    h3("Ma\u2019lumotlarni zaxiralash (backup)")
    body("Ma\u2019lumotlar bazasi va fayllar muntazam ravishda zaxiralanib (backup) "
         "turilishi kerak. Avtomatik zaxiralash tizimi har kuni yoki har soatda "
         "ma\u2019lumotlarning nusxasini xavfsiz joyda saqlaydi. Bu texnik nosozlik, "
         "kiberhujum yoki inson xatosi yuz berganda ma\u2019lumotlarni tiklash imkonini "
         "beradi.")
    h3("Monitoring va shaxsiy ma\u2019lumotlar siyosati")
    body("Platformada yuzaga keladigan xatolarni real vaqt rejimida aniqlash uchun "
         "Sentry kabi monitoring xizmatlaridan foydalanish maqsadga muvofiq. "
         "Foydalanuvchilar xatti-harakatini tahlil qilishda Google Analytics yordam "
         "beradi. Mijozlarning shaxsiy ma\u2019lumotlarini qayta ishlashda esa shaffoflik "
         "tamoyiliga amal qilinadi: foydalanuvchi o\u2018z ma\u2019lumotlarining qanday "
         "ishlatilishini bilishi va bunga rozilik berishi kerak. Maxfiylik siyosati "
         "(privacy policy) saytda ochiq e\u2019lon qilinadi.")
    body("Xulosa qilib aytganda, xavfsizlik va ma\u2019lumotlarni himoyalash qurilish "
         "kompaniyasi saytining ajralmas qismidir. To\u2018g\u2018ri tashkil etilgan "
         "autentifikatsiya, kuchli shifrlash, hujumlardan himoya mexanizmlari, "
         "muntazam zaxiralash va monitoring tizimi platformaning barqarorligi hamda "
         "mijozlar ishonchini ta\u2019minlaydi.")
    h3("Xavfsizlik bo\u2018yicha amaliy tavsiyalar")
    bullet("Barcha parollarni Bcrypt yoki Argon2 algoritmi bilan hashlash va hech "
           "qachon ochiq matnda saqlamaslik.")
    bullet("Administrator paneliga kirishda ikki bosqichli autentifikatsiyani (2FA) "
           "yoqish.")
    bullet("Saytni doimo HTTPS orqali ishlatish va SSL sertifikatini muntazam "
           "yangilab turish.")
    bullet("Dasturiy ta\u2019minot va kutubxonalarni yangilanishlardan xabardor bo\u2018lib, "
           "muntazam yangilab borish (xavfsizlik yamoqlari).")
    bullet("Ma\u2019lumotlar bazasini har kuni avtomatik zaxiralash va nusxalarni alohida "
           "xavfsiz joyda saqlash.")
    bullet("Foydalanuvchi kiritmalarini har doim server tomonida tekshirish va "
           "tozalash.")
    body("Ushbu tavsiyalarga amal qilish saytni eng keng tarqalgan kiberhujumlardan "
         "himoya qiladi va mijoz ma\u2019lumotlarining maxfiyligini ta\u2019minlaydi. "
         "Xavfsizlik \u2014 bu bir martalik chora emas, balki doimiy nazorat va "
         "yangilanishni talab qiluvchi uzluksiz jarayondir.")
    pagebreak()


    # --------------------------------------------------------------------
    h2("2.4. Web saytning amaliy qismi va asosiy modullari")
    body("Ushbu bo\u2018limda qurilish kompaniyasi web saytining amalda ishlab "
         "chiqilishi, asosiy modullari va ularning ishlash mantig\u2018i ko\u2018rib chiqiladi. "
         "Sayt komponentli yondashuv asosida qurilgan bo\u2018lib, har bir modul mustaqil "
         "ishlab chiqilgan va keyin yagona tizimga birlashtirilgan. Bu yondashuv kodni "
         "qayta ishlatish, sinash va saqlashni osonlashtiradi.")
    h3("Loyihaning umumiy tuzilmasi")
    body("Loyiha fayllari quyidagi mantiqiy tuzilmaga ega bo\u2018ladi: frontend qismida "
         "sahifalar (pages), qayta ishlatiladigan komponentlar (components), uslublar "
         "(styles) va statik fayllar (assets) ajratiladi. Backend qismida esa marshrutlar "
         "(routes), kontrollerlar (controllers), modellar (models) va yordamchi "
         "funksiyalar (utils) joylashadi. Bunday tuzilma kodni tartibli saqlaydi va "
         "jamoaviy ishlashni osonlashtiradi.")
    code_line("construction-website/")
    code_line("  frontend/")
    code_line("    pages/        # index, services, projects, about, contact")
    code_line("    components/    # Header, Footer, Card, Form, Calculator")
    code_line("    styles/        # global.css, tailwind config")
    code_line("    assets/        # images, icons, fonts")
    code_line("  backend/")
    code_line("    routes/        # services, projects, requests, auth")
    code_line("    controllers/   # biznes-logika")
    code_line("    models/        # ma'lumotlar bazasi modellari")
    code_line("    middleware/    # auth, validation, rate-limit")
    code_line("  database/")
    code_line("    migrations/    # jadval sxemalari")
    code_line("    seeders/       # boshlang'ich ma'lumotlar")
    spacer(1)
    h3("1-modul: Bosh sahifa va navigatsiya")
    body("Bosh sahifa moduli kompaniyaning birinchi taassurotini yaratadi. U "
         "navigatsiya paneli (Header), bosh banner (Hero), xizmatlar qisqacha sharhi, "
         "tanlangan loyihalar, statistik bloklar va sahifa pasti (Footer) "
         "komponentlaridan tashkil topadi. Navigatsiya paneli barcha sahifalarda bir "
         "xil bo\u2018lib, mobil versiyada \u201cgamburger\u201d menyuga aylanadi. Bosh banner "
         "diqqatni jalb qiluvchi rasm va aniq chaqiruv tugmasi bilan jihozlanadi.")
    h3("2-modul: Xizmatlar moduli")
    body("Xizmatlar moduli ma\u2019lumotlar bazasidagi services jadvalidan ma\u2019lumotni "
         "olib, ularni kartochkalar ko\u2018rinishida taqdim etadi. Har bir xizmat uchun "
         "alohida batafsil sahifa dinamik tarzda yaratiladi. Administrator yangi "
         "xizmat qo\u2018shganda, u avtomatik ravishda saytda paydo bo\u2018ladi. Bu modul "
         "REST API orqali backend bilan bog\u2018lanadi: GET /api/services so\u2018rovi barcha "
         "xizmatlarni qaytaradi.")
    h3("3-modul: Portfolio moduli")
    body("Portfolio moduli loyihalarni filtrlash va galereya ko\u2018rinishida namoyish "
         "etish funksiyasini bajaradi. Foydalanuvchi loyihalarni toifa va holat "
         "bo\u2018yicha filtrlaganda, frontend backendga tegishli parametrlar bilan so\u2018rov "
         "yuboradi va natijani qayta renderlaydi. Har bir loyiha kartochkasi bosilganda "
         "loyiha tafsilotlari sahifasi ochiladi, u yerda rasm galereyasi (lightbox) va "
         "to\u2018liq tavsif joylashgan.")
    h3("4-modul: Narx kalkulyatori")
    body("Narx kalkulyatori \u2014 saytning o\u2018ziga xos va qiymatli moduli. U mijoz "
         "kiritgan parametrlar (qurilish turi, maydon, qavatlar soni, materiallar "
         "sinfi) asosida taxminiy narxni hisoblaydi. Hisoblash mantig\u2018i quyidagi "
         "soddalashtirilgan misolda ko\u2018rsatilgan:")
    code_line("function hisoblaNarx(maydon, qavat, sinf) {")
    code_line("  const asosiyNarx = 350; // 1 m2 uchun bazaviy narx (USD)")
    code_line("  const sinfKoef = { 'oddiy': 1.0, 'biznes': 1.4, 'lyuks': 1.9 };")
    code_line("  let narx = maydon * asosiyNarx * sinfKoef[sinf];")
    code_line("  narx = narx * (1 + (qavat - 1) * 0.05); // har qavat +5%")
    code_line("  return Math.round(narx);")
    code_line("}")
    spacer(1)
    body("Kalkulyator natijasi bilan birga mijozdan aloqa ma\u2019lumotlari so\u2018raladi va "
         "so\u2018rov requests jadvaliga saqlanadi. Shu tariqa kompaniya sifatli, "
         "xizmatga qiziqqan mijoz kontaktlarini yig\u2018adi.")
    h3("5-modul: So\u2018rov va aloqa moduli")
    body("Bu modul mijozdan kelgan so\u2018rovlarni qabul qiladi va saqlaydi. Forma "
         "to\u2018ldirilganda ma\u2019lumotlar avval frontendda, so\u2018ngra backendda tekshiriladi. "
         "Muvaffaqiyatli yuborilgandan keyin mijozga tasdiq xabari ko\u2018rsatiladi, "
         "menejerga esa elektron pochta yoki Telegram orqali bildirishnoma yuboriladi. "
         "Bu mijoz bilan tezkor aloqani ta\u2019minlaydi.")
    h3("6-modul: Administrator paneli")
    body("Administrator paneli saytning \u201cyuragi\u201d hisoblanadi. U himoyalangan "
         "(autentifikatsiya talab qiluvchi) bo\u2018lim bo\u2018lib, kompaniya xodimlariga "
         "xizmatlar, loyihalar, yangiliklar va sozlamalarni boshqarish imkonini "
         "beradi. Panel shuningdek mijoz so\u2018rovlarini ko\u2018rish, ularning holatini "
         "yangilash va asosiy statistik ko\u2018rsatkichlarni (so\u2018rovlar soni, "
         "ko\u2018rishlar) kuzatish vazifasini bajaradi.")
    h3("7-modul: Blog va yangiliklar moduli")
    body("Blog moduli kompaniya yangiliklari, yakunlangan loyihalar haqidagi "
         "maqolalar va qurilish bo\u2018yicha foydali maslahatlarni e\u2019lon qilish uchun "
         "xizmat qiladi. Maqolalar administrator paneli orqali qo\u2018shiladi va news "
         "jadvalida saqlanadi. Har bir maqola alohida sahifaga, qulay o\u2018qish "
         "formatiga va ijtimoiy tarmoqlarda ulashish tugmalariga ega. Bu modul "
         "saytning qidiruv tizimlaridagi ko\u2018rinishini (SEO) sezilarli yaxshilaydi va "
         "muntazam tashriflar oqimini ta\u2019minlaydi.")
    h3("8-modul: Ko\u2018p tillilik moduli")
    body("O\u2018zbekiston bozori uchun ko\u2018p tillilik \u2014 muhim talab. Ushbu modul saytning "
         "o\u2018zbek, rus va ingliz tillarida ishlashini ta\u2019minlaydi. Foydalanuvchi til "
         "almashtirgich orqali qulay tilni tanlaydi va barcha interfeys elementlari "
         "hamda kontent tanlangan tilda ko\u2018rsatiladi. Tarjimalar alohida resurs "
         "fayllarida saqlanadi, bu esa yangi tillarni qo\u2018shishni osonlashtiradi. "
         "Ko\u2018p tillilik kompaniyaning auditoriyasini kengaytiradi va xorijiy "
         "mijozlarni jalb qilish imkonini beradi.")
    h3("Testlash va joylashtirish (deployment)")
    body("Sayt ishlab chiqilgandan keyin u sinovdan o\u2018tkaziladi: turli brauzer va "
         "qurilmalarda ko\u2018rinishi, formalar va kalkulyatorning to\u2018g\u2018ri ishlashi "
         "tekshiriladi. So\u2018ngra sayt hosting yoki bulutli platformaga (masalan, "
         "Vercel, Netlify yoki VPS server) joylashtiriladi. Domen ulanadi, SSL "
         "sertifikati o\u2018rnatiladi va sayt qidiruv tizimlariga (Google) ro\u2018yxatdan "
         "o\u2018tkaziladi. Joylashtirishdan keyin saytning ishlashi monitoring qilib "
         "boriladi.")
    body("Shunday qilib, qurilish kompaniyasi web sayti modulli arxitektura asosida "
         "ishlab chiqilib, har bir modul aniq vazifani bajaradi. Modullarning yagona "
         "tizimga uyg\u2018un birlashtirilishi saytning to\u2018laqonli, qulay va samarali "
         "ishlashini ta\u2019minlaydi. Ilova qismida saytning namunaviy dasturiy kodi "
         "keltirilgan.")
    pagebreak()


    # --------------------------------------------------------------------
    h2("2.5. Saytni qidiruv tizimlarida ilgari surish (SEO) va onlayn marketing")
    body("Web saytni yaratishning o\u2018zi yetarli emas \u2014 uni potensial mijozlar topishi "
         "kerak. Aynan shu vazifani qidiruv tizimlarida ilgari surish (SEO \u2014 Search "
         "Engine Optimization) va onlayn marketing hal qiladi. Qurilish kompaniyasi "
         "uchun mijozlarning aksariyati Google qidiruvi orqali kelishini hisobga "
         "olsak, saytning qidiruv natijalarida yuqori o\u2018rinda turishi biznes "
         "muvaffaqiyatining muhim omilidir. Ushbu bo\u2018limda saytni ilgari surishning "
         "asosiy usullari ko\u2018rib chiqiladi.")
    h3("Texnik SEO")
    body("Texnik SEO saytning qidiruv tizimlari tomonidan to\u2018g\u2018ri o\u2018qilishi va "
         "indekslanishini ta\u2019minlaydi. Bunga sahifalarning tez yuklanishi, mobil "
         "qurilmalarga moslashganligi (responsive), to\u2018g\u2018ri URL tuzilmasi, sayt "
         "xaritasi (sitemap.xml) va robots.txt fayllarining mavjudligi kiradi. "
         "Shuningdek, har bir sahifaning meta-teglari (title, description), sarlavhalar "
         "ierarxiyasi (h1, h2, h3) va rasmlar uchun alt-matnlar to\u2018g\u2018ri "
         "to\u2018ldirilishi kerak. Next.js kabi server-side rendering qo\u2018llab-quvvatlovchi "
         "freymvorklar texnik SEO uchun ayniqsa qulay.")
    h3("Kontent SEO va kalit so\u2018zlar")
    body("Kontent SEO mijozlar qidiruvda ishlatadigan so\u2018zlarga (kalit so\u2018zlarga) "
         "asoslangan sifatli matn yaratishni nazarda tutadi. Qurilish kompaniyasi "
         "uchun \u201cToshkentda uy qurish\u201d, \u201ckottej loyihalari\u201d, \u201ckalit ostida "
         "qurilish narxi\u201d kabi so\u2018rovlar muhim kalit so\u2018zlar bo\u2018lishi mumkin. Blog "
         "bo\u2018limidagi foydali maqolalar (masalan, \u201cUy qurish bosqichlari\u201d yoki "
         "\u201cQurilish materiallarini tanlash\u201d) ushbu kalit so\u2018zlar bo\u2018yicha saytga "
         "tashriflarni oshiradi. Kontent muntazam yangilanib turishi qidiruv "
         "tizimlarida saytning obro\u2018sini mustahkamlaydi.")
    h3("Lokal SEO")
    body("Qurilish kompaniyasi odatda muayyan hudud yoki shaharda faoliyat yuritadi, "
         "shu sababli lokal SEO katta ahamiyatga ega. Google Business Profile "
         "(Google biznes profili) yaratish, kompaniyaning manzili, telefon raqami va "
         "ish vaqtini to\u2018g\u2018ri ko\u2018rsatish, mijozlardan sharhlar yig\u2018ish saytning "
         "mahalliy qidiruv natijalarida va xaritada ko\u2018rinishini oshiradi. Bu \u201cyaqin "
         "atrofdagi qurilish kompaniyasi\u201d kabi so\u2018rovlar bo\u2018yicha mijozlarni jalb "
         "qilishga yordam beradi.")
    h3("Pullik reklama va ijtimoiy tarmoqlar")
    body("Organik (tabiiy) SEO natijalari vaqt talab qiladi, shu sababli tezkor natija "
         "uchun pullik reklama \u2014 Google Ads va ijtimoiy tarmoqlardagi reklama "
         "(Facebook, Instagram, Telegram) \u2014 qo\u2018llaniladi. Bu reklama aniq maqsadli "
         "auditoriyaga (masalan, ma\u2019lum hududda yashovchi, uy qurishga qiziqqan "
         "foydalanuvchilarga) yo\u2018naltiriladi. Ijtimoiy tarmoqlarda kompaniyaning "
         "yakunlangan loyihalarini, qurilish jarayonini va mijozlar fikrlarini "
         "muntazam joylab borish brendni mustahkamlaydi va saytga qo\u2018shimcha "
         "tashriflarni keltiradi.")
    h3("Analitika va konversiyani kuzatish")
    body("Marketing samaradorligini o\u2018lchash uchun analitika vositalari zarur. "
         "Google Analytics va Google Search Console saytga qancha tashrif "
         "kelayotgani, foydalanuvchilar qaysi sahifalarda ko\u2018p vaqt o\u2018tkazayotgani "
         "va qaysi kanallar eng samarali ekanligini ko\u2018rsatadi. Konversiya "
         "(so\u2018rov qoldirgan yoki qo\u2018ng\u2018iroq qilgan mijozlar ulushi) kuzatib "
         "borilishi, marketing byudjetini eng samarali kanallarga yo\u2018naltirish "
         "imkonini beradi. Shunday qilib, SEO va onlayn marketing saytni shunchaki "
         "vizit-kartadan haqiqiy mijoz jalb qiluvchi vositaga aylantiradi.")
    pagebreak()

    # --------------------------------------------------------------------
    h2("2.6. Texnik talablar, testlash va loyihaning iqtisodiy samaradorligi")
    body("Loyihaning muvaffaqiyatli amalga oshirilishi va barqaror ishlashi uchun "
         "aniq texnik talablar belgilanishi, sayt har tomonlama sinovdan o\u2018tkazilishi "
         "va uning iqtisodiy samaradorligi baholanishi lozim. Ushbu bo\u2018lim mazkur "
         "masalalarni qamrab oladi.")
    h3("Texnik talablar")
    body("Web sayt zamonaviy texnik talablarga javob berishi kerak. Asosiy talablar "
         "quyidagilar:")
    bullet("Yuklanish tezligi: bosh sahifa 3 soniyadan tez yuklanishi kerak, aks holda "
           "foydalanuvchilarning katta qismi saytni tark etadi.")
    bullet("Mobil moslashuvchanlik: sayt barcha ekran o\u2018lchamlarida (smartfon, "
           "planshet, kompyuter) to\u2018g\u2018ri ko\u2018rinishi shart.")
    bullet("Brauzerlararo moslik: sayt Chrome, Firefox, Safari, Edge kabi asosiy "
           "brauzerlarda bir xil ishlashi kerak.")
    bullet("Xavfsizlik: HTTPS, ma\u2019lumotlarni shifrlash va hujumlardan himoya majburiy.")
    bullet("Mavjudlik (uptime): sayt yiliga kamida 99,5 foiz vaqt ishlashi (uptime) "
           "ta\u2019minlanishi lozim.")
    bullet("Kengaytiriluvchanlik: arxitektura kelajakda yangi funksiyalar qo\u2018shish "
           "imkonini berishi kerak.")
    h3("Testlash turlari")
    body("Sayt foydalanuvchilarga taqdim etilishidan oldin bir necha bosqichli "
         "sinovdan o\u2018tkaziladi:")
    bullet("Funksional testlash \u2014 barcha tugmalar, formalar, kalkulyator va "
           "havolalarning to\u2018g\u2018ri ishlashini tekshirish.")
    bullet("Moslashuvchanlik (responsive) testi \u2014 turli qurilma va ekran o\u2018lchamlarida "
           "ko\u2018rinishni tekshirish.")
    bullet("Tezlik testi \u2014 Google PageSpeed Insights kabi vositalar yordamida "
           "yuklanish tezligini o\u2018lchash va optimallashtirish.")
    bullet("Xavfsizlik testi \u2014 SQL Injection, XSS va boshqa zaifliklarni aniqlash.")
    bullet("Foydalanuvchanlik (usability) testi \u2014 haqiqiy foydalanuvchilar yordamida "
           "interfeysning qulayligini baholash.")
    body("Topilgan kamchiliklar bartaraf etilgandan keyin sayt joylashtiriladi va "
         "doimiy monitoring ostida ushlanadi.")
    h3("Loyihaning iqtisodiy samaradorligi")
    body("Web sayt yaratish kompaniya uchun investitsiya hisoblanadi va uning "
         "iqtisodiy samaradorligi baholanishi kerak. Xarajatlar saytni ishlab "
         "chiqish, domen va hosting, hamda doimiy texnik xizmat va marketingdan "
         "iborat. Foyda esa quyidagi yo\u2018nalishlarda namoyon bo\u2018ladi:")
    bullet("Yangi mijozlar oqimi: sayt orqali kelgan har bir so\u2018rov potensial "
           "buyurtmaga aylanishi mumkin.")
    bullet("Marketing xarajatlarining kamayishi: onlayn kanal an\u2019anaviy reklamadan "
           "ko\u2018ra arzonroq va aniqroq.")
    bullet("Vaqt tejash: mijoz savollariga avtomatik javoblar va kalkulyator menejerlar "
           "yukini kamaytiradi.")
    bullet("Brend qiymatining oshishi: professional sayt kompaniyaning bozordagi "
           "obro\u2018sini va ishonchini mustahkamlaydi.")
    body("Iqtisodiy samaradorlikni baholashda ROI (Return on Investment \u2014 "
         "investitsiya rentabelligi) ko\u2018rsatkichidan foydalaniladi. U saytga "
         "sarflangan xarajatlar va undan olingan foydani taqqoslaydi. Amaliyot "
         "shuni ko\u2018rsatadiki, to\u2018g\u2018ri ishlab chiqilgan va ilgari surilgan qurilish "
         "kompaniyasi sayti odatda bir yil ichida o\u2018ziga sarflangan mablag\u2018ni "
         "qoplaydi va keyinchalik doimiy daromad manbaiga aylanadi. Bu loyihaning "
         "nafaqat texnik, balki iqtisodiy jihatdan ham maqsadga muvofiqligini "
         "tasdiqlaydi.")
    pagebreak()

    # ====================================================================
    # III. XULOSA
    # ====================================================================
    h1("III. XULOSA")
    body("Qurilish kompaniyasi web sayti zamonaviy biznesning dolzarb ehtiyojlariga "
         "javob beruvchi muhim raqamli vositadir. Ushbu loyiha ishi davomida olib "
         "borilgan tahlillar shuni ko\u2018rsatdiki, O\u2018zbekistonda qurilish sohasining "
         "jadal rivojlanishi va bozordagi raqobatning kuchayishi sharoitida "
         "kompaniyalar uchun professional onlayn mavjudlik \u2014 bu zaruratga aylangan. "
         "Web sayt kompaniyaning raqamli yuzi bo\u2018lib, u mijozlar bilan birinchi aloqa "
         "nuqtasi, marketing kanali va savdo vositasi vazifasini bir vaqtning o\u2018zida "
         "bajaradi.")
    body("Loyiha ishining nazariy qismida qurilish sohasini raqamlashtirish zarurati "
         "asoslab berildi. An\u2019anaviy ish yuritish usullarining kamchiliklari \u2014 "
         "axborotning tarqoqligi, cheklangan auditoriya, sekin aloqa va shaffoflik "
         "yetishmasligi \u2014 tahlil qilindi. Raqamli yondashuv esa keng auditoriya, 24/7 "
         "mavjudlik, tezkor aloqa va brendni mustahkamlash kabi sezilarli afzalliklarni "
         "taklif etishi ko\u2018rsatildi. Shuningdek, qurilish kompaniyasi saytining asosiy "
         "funksional modullari va web dizayn, UX/UI tamoyillari batafsil yoritildi.")
    body("Loyiha qismida saytning texnik jihatlari ishlab chiqildi. Uch qavatli "
         "arxitektura \u2014 taqdimot qatlami (frontend), biznes-logika qatlami (backend) "
         "va ma\u2019lumotlar qatlami (database) \u2014 tizimning barqarorligini va "
         "kengaytirilishini ta\u2019minlovchi asos sifatida tanlandi. Frontend uchun HTML5, "
         "CSS3, JavaScript, React.js va Next.js, backend uchun Node.js, Express.js "
         "yoki Laravel, ma\u2019lumotlar bazasi uchun PostgreSQL yoki MySQL kabi zamonaviy "
         "texnologiyalar tavsiya etildi. Ma\u2019lumotlar bazasi modeli xizmatlar, "
         "loyihalar, so\u2018rovlar, yangiliklar va administrator ma\u2019lumotlarini tizimli "
         "saqlash uchun loyihalandi.")
    body("Xavfsizlik masalalariga alohida e\u2019tibor qaratildi. JWT tokenlar orqali "
         "autentifikatsiya, Bcrypt yordamida parollarni hashlash, HTTPS orqali "
         "ma\u2019lumotlarni shifrlash, SQL Injection, XSS va CSRF hujumlaridan himoya, "
         "CAPTCHA va rate limiting, shuningdek muntazam zaxiralash kabi choralar "
         "saytning va mijoz ma\u2019lumotlarining xavfsizligini ta\u2019minlash uchun zarurligi "
         "asoslab berildi.")
    body("Saytning amaliy qismida uning asosiy modullari \u2014 bosh sahifa va "
         "navigatsiya, xizmatlar, portfolio, narx kalkulyatori, so\u2018rov va aloqa "
         "moduli hamda administrator paneli \u2014 ishlab chiqildi va ularning ishlash "
         "mantig\u2018i tushuntirildi. Modulli arxitektura kodni qayta ishlatish, sinash "
         "va saqlashni osonlashtirishi ko\u2018rsatildi. Narx kalkulyatori esa saytning "
         "mijozga qiymat yetkazuvchi va sifatli so\u2018rovlarni yig\u2018uvchi o\u2018ziga xos "
         "moduli sifatida ajralib turdi.")
    body("Loyihaning amaliy ahamiyati shundaki, ishlab chiqilgan web sayt qurilish "
         "kompaniyasiga bir qator real foydalarni keltiradi: bozordagi "
         "raqobatbardoshlikni oshiradi, mijozlar bilan aloqani avtomatlashtiradi va "
         "soddalashtiradi, kompaniya portfoliosini keng auditoriyaga namoyish etadi, "
         "marketing xarajatlarini optimallashtiradi va yangi mijozlar oqimini "
         "ta\u2019minlaydi. Bularning barchasi pirovardida kompaniyaning daromadi va "
         "obro\u2018sining oshishiga xizmat qiladi.")
    body("Kelajakda loyihani yanada rivojlantirish bo\u2018yicha bir qator istiqbolli "
         "yo\u2018nalishlar mavjud. Bularga sun\u2019iy intellekt asosidagi chat-bot orqali "
         "mijozlarga avtomatik maslahat berish, loyihalarni 3D va virtual reallik "
         "(VR) formatida namoyish etish, mobil ilova ishlab chiqish, qurilish "
         "jarayonini onlayn kuzatish uchun mijoz kabineti hamda CRM va boshqaruv "
         "tizimlari bilan to\u2018liq integratsiya kiradi. Ushbu yo\u2018nalishlar saytni "
         "yanada qulay, funksional va raqobatbardosh qiladi.")
    body("Umumiy xulosa sifatida aytish mumkinki, qurilish kompaniyasi uchun zamonaviy "
         "web sayt yaratish \u2014 bu nafaqat texnologik yechim, balki kompaniyaning "
         "raqamli transformatsiyasi va uzoq muddatli rivojlanishining asosidir. "
         "To\u2018g\u2018ri loyihalangan, professional dizaynga ega, xavfsiz va funksional "
         "jihatdan boy sayt kompaniyani bozorda mustahkam pozitsiyaga olib chiqadi va "
         "uning kelajakdagi o\u2018sishiga zamin yaratadi.")
    body("Mazkur loyiha ishi doirasida ishlab chiqilgan yondashuv va texnik yechimlar "
         "real amaliyotda qo\u2018llanilishi mumkin bo\u2018lgan tayyor model sifatida xizmat "
         "qiladi. Loyiha qurilish sohasini raqamlashtirish bo\u2018yicha kelgusi "
         "tadqiqotlar uchun ham asos bo\u2018la oladi. Umid qilamizki, ushbu ish nafaqat "
         "qurilish kompaniyalari, balki web dasturlash sohasidagi mutaxassis va "
         "talabalar uchun ham foydali manba bo\u2018lib xizmat qiladi.")
    pagebreak()

    # ====================================================================
    # IV. FOYDALANILGAN ADABIYOTLAR
    # ====================================================================
    h1("IV. FOYDALANILGAN ADABIYOTLAR")
    refs = [
        "O\u2018zbekiston Respublikasi Statistika agentligi. (2024). Qurilish sohasi "
        "ko\u2018rsatkichlari to\u2018g\u2018risida statistik byulleten. Toshkent.",
        "Karimov, A. (2023). Raqamli iqtisodiyot va elektron tijorat. Toshkent: "
        "Iqtisod nashriyoti.",
        "Abdullayev, J. (2022). Web dasturlash va zamonaviy texnologiyalar. Toshkent: "
        "IT nashriyoti.",
        "Nielsen, J. (2020). Usability Engineering. Morgan Kaufmann.",
        "Krug, S. (2014). Don\u2019t Make Me Think, Revisited: A Common Sense Approach to "
        "Web Usability. New Riders.",
        "Martin, R. (2018). Clean Architecture. Prentice Hall.",
        "Flanagan, D. (2020). JavaScript: The Definitive Guide. O\u2019Reilly Media.",
        "Duckett, J. (2021). HTML & CSS: Design and Build Websites. Wiley.",
        "Banks, A. & Porcello, E. (2020). Learning React. O\u2019Reilly Media.",
        "Mozilla Developer Network. (2024). Web Technologies Documentation. "
        "https://developer.mozilla.org",
        "W3Schools. (2024). Web Development Tutorials. https://www.w3schools.com",
        "React Documentation. (2024). React Official Guide. https://react.dev",
        "Next.js Documentation. (2024). https://nextjs.org/docs",
        "Tailwind CSS Documentation. (2024). https://tailwindcss.com/docs",
        "OWASP Foundation. (2024). OWASP Top Ten Web Application Security Risks. "
        "https://owasp.org",
    ]
    for i, r in enumerate(refs, 1):
        numbered("%d." % i, r)
    pagebreak()


    # ====================================================================
    # V. ILOVA
    # ====================================================================
    h1("V. ILOVA")
    center("(Loyiha dasturiy kodi \u2014 namuna)", italic=True, size=26, after=160)
    body("Quyida qurilish kompaniyasi web saytining soddalashtirilgan namunaviy "
         "kodi (HTML, CSS va JavaScript) keltirilgan. Ushbu demo sahifa bosh banner, "
         "xizmatlar bo\u2018limi, portfolio kartochkalari va narx kalkulyatorini namoyish "
         "etadi.")
    h3("Web sayt kodi (index.html):")
    appendix_code = r'''<!DOCTYPE html>
<html lang="uz">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>BunyodStroy - Qurilish kompaniyasi</title>
  <style>
    :root {
      --bg: #0f172a;
      --card: #1e293b;
      --muted: #94a3b8;
      --text: #e2e8f0;
      --accent: #f59e0b;
      --accent2: #3b82f6;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Inter', system-ui, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
    }
    .container { max-width: 1180px; margin: 0 auto; padding: 0 20px; }
    header {
      display: flex; justify-content: space-between; align-items: center;
      padding: 18px 0; border-bottom: 1px solid rgba(255,255,255,0.06);
    }
    .logo { font-size: 22px; font-weight: 800; color: var(--accent); }
    nav a { color: var(--muted); margin-left: 22px; text-decoration: none; }
    nav a:hover { color: var(--text); }
    .btn {
      background: var(--accent); color: #1a1207; border: none;
      padding: 10px 20px; border-radius: 8px; font-weight: 700; cursor: pointer;
    }
    .hero {
      display: grid; grid-template-columns: 1.2fr 1fr; gap: 30px;
      align-items: center; padding: 60px 0;
    }
    .hero h1 { font-size: 40px; line-height: 1.15; margin-bottom: 16px; }
    .hero p { color: var(--muted); margin-bottom: 24px; font-size: 18px; }
    .stats { display: flex; gap: 30px; margin-top: 30px; }
    .stat b { font-size: 28px; color: var(--accent); display: block; }
    .section { padding: 50px 0; }
    .section h2 { font-size: 30px; margin-bottom: 24px; text-align: center; }
    .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
    .card {
      background: var(--card); border-radius: 14px; padding: 24px;
      border: 1px solid rgba(255,255,255,0.05); transition: transform .2s;
    }
    .card:hover { transform: translateY(-6px); }
    .card h3 { color: var(--accent2); margin-bottom: 10px; }
    .card p { color: var(--muted); font-size: 15px; }
    .calc {
      background: var(--card); border-radius: 14px; padding: 30px;
      max-width: 560px; margin: 0 auto;
    }
    .calc label { display: block; margin: 12px 0 6px; color: var(--muted); }
    .calc input, .calc select {
      width: 100%; padding: 10px; border-radius: 8px;
      border: 1px solid rgba(255,255,255,0.1);
      background: var(--bg); color: var(--text);
    }
    .result { margin-top: 20px; font-size: 22px; font-weight: 800; color: var(--accent); }
    footer { padding: 30px 0; text-align: center; color: var(--muted);
      border-top: 1px solid rgba(255,255,255,0.06); margin-top: 40px; }
    @media (max-width: 860px) {
      .hero { grid-template-columns: 1fr; }
      .grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="logo">BunyodStroy</div>
      <nav>
        <a href="#services">Xizmatlar</a>
        <a href="#projects">Loyihalar</a>
        <a href="#calc">Kalkulyator</a>
        <a href="#contact">Aloqa</a>
      </nav>
      <button class="btn">Konsultatsiya</button>
    </header>

    <section class="hero">
      <div>
        <h1>Orzuingizdagi binoni biz quramiz</h1>
        <p>15 yillik tajriba, 250+ yakunlangan loyiha va ishonchli sifat kafolati
           bilan turar-joy hamda tijorat obyektlarini kalit ostida quramiz.</p>
        <button class="btn">Loyiha buyurtma qilish</button>
        <div class="stats">
          <div class="stat"><b>250+</b> Loyihalar</div>
          <div class="stat"><b>15</b> Yil tajriba</div>
          <div class="stat"><b>98%</b> Mamnun mijozlar</div>
        </div>
      </div>
      <div style="background:linear-gradient(135deg,#3b82f6,#f59e0b);height:300px;border-radius:16px;"></div>
    </section>

    <section class="section" id="services">
      <h2>Bizning xizmatlar</h2>
      <div class="grid">
        <div class="card"><h3>Turar-joy qurilishi</h3>
          <p>Yakka tartibdagi uylar, kottejlar va ko'p qavatli majmualar.</p></div>
        <div class="card"><h3>Tijorat qurilishi</h3>
          <p>Ofis binolari, savdo markazlari va sanoat obyektlari.</p></div>
        <div class="card"><h3>Ta'mirlash</h3>
          <p>Binolarni qayta jihozlash va zamonaviy rekonstruksiya.</p></div>
      </div>
    </section>

    <section class="section" id="calc">
      <h2>Narx kalkulyatori</h2>
      <div class="calc">
        <label>Maydon (m2)</label>
        <input type="number" id="maydon" value="120" />
        <label>Qavatlar soni</label>
        <input type="number" id="qavat" value="2" />
        <label>Materiallar sinfi</label>
        <select id="sinf">
          <option value="oddiy">Oddiy</option>
          <option value="biznes">Biznes</option>
          <option value="lyuks">Lyuks</option>
        </select>
        <button class="btn" style="margin-top:18px;width:100%" onclick="hisobla()">
          Narxni hisoblash
        </button>
        <div class="result" id="natija"></div>
      </div>
    </section>

    <footer id="contact">
      <p>BunyodStroy &copy; 2025 | Tel: +998 90 123 45 67 | Farg'ona sh.</p>
    </footer>
  </div>

  <script>
    function hisobla() {
      const maydon = Number(document.getElementById('maydon').value);
      const qavat  = Number(document.getElementById('qavat').value);
      const sinf   = document.getElementById('sinf').value;
      const asosiyNarx = 350; // 1 m2 uchun bazaviy narx (USD)
      const koef = { oddiy: 1.0, biznes: 1.4, lyuks: 1.9 };
      let narx = maydon * asosiyNarx * koef[sinf];
      narx = narx * (1 + (qavat - 1) * 0.05);
      document.getElementById('natija').textContent =
        'Taxminiy narx: $' + Math.round(narx).toLocaleString();
    }
  </script>
</body>
</html>'''
    for ln in appendix_code.split("\n"):
        code_line(ln if ln.strip() else "\u00a0")




    spacer(1)
    h3("Ma\u2019lumotlar bazasi sxemasi (schema.sql):")
    sql_code = r'''-- Administratorlar jadvali
CREATE TABLE admins (
    id          SERIAL PRIMARY KEY,
    ism         VARCHAR(100) NOT NULL,
    email       VARCHAR(150) UNIQUE NOT NULL,
    parol_hash  VARCHAR(255) NOT NULL,
    rol         VARCHAR(30)  DEFAULT 'menejer',
    created_at  TIMESTAMP    DEFAULT NOW()
);

-- Xizmatlar jadvali
CREATE TABLE services (
    id          SERIAL PRIMARY KEY,
    nom         VARCHAR(150) NOT NULL,
    tavsif      TEXT,
    ikona       VARCHAR(255),
    narx_min    NUMERIC(12,2),
    tartib      INT DEFAULT 0
);

-- Loyihalar (portfolio) jadvali
CREATE TABLE projects (
    id          SERIAL PRIMARY KEY,
    nom         VARCHAR(200) NOT NULL,
    tavsif      TEXT,
    toifa       VARCHAR(50),       -- turar-joy | tijorat | ta'mirlash
    joylashuv   VARCHAR(200),
    maydon      NUMERIC(10,2),
    muddat      VARCHAR(50),
    holat       VARCHAR(30) DEFAULT 'yakunlangan',
    asosiy_rasm VARCHAR(255),
    created_at  TIMESTAMP DEFAULT NOW()
);

-- Loyiha rasmlari jadvali (1:N)
CREATE TABLE project_images (
    id          SERIAL PRIMARY KEY,
    project_id  INT REFERENCES projects(id) ON DELETE CASCADE,
    url         VARCHAR(255) NOT NULL,
    is_primary  BOOLEAN DEFAULT FALSE,
    tartib      INT DEFAULT 0
);

-- Mijoz so'rovlari jadvali
CREATE TABLE requests (
    id          SERIAL PRIMARY KEY,
    ism         VARCHAR(100) NOT NULL,
    telefon     VARCHAR(30)  NOT NULL,
    email       VARCHAR(150),
    service_id  INT REFERENCES services(id),
    xabar       TEXT,
    hisob_narx  NUMERIC(12,2),
    holat       VARCHAR(30) DEFAULT 'yangi',
    created_at  TIMESTAMP DEFAULT NOW()
);

-- Tezkor qidiruv uchun indekslar
CREATE INDEX idx_projects_toifa ON projects(toifa);
CREATE INDEX idx_requests_holat ON requests(holat);'''
    for ln in sql_code.split("\n"):
        code_line(ln if ln.strip() else "\u00a0")

    spacer(1)
    h3("Backend API namunasi (server.js \u2014 Node.js / Express):")
    api_code = r'''const express = require('express');
const { Pool } = require('pg');
const app = express();
app.use(express.json());

const db = new Pool({ connectionString: process.env.DATABASE_URL });

// Barcha loyihalarni olish (filtr bilan)
app.get('/api/projects', async (req, res) => {
  const { toifa } = req.query;
  let sql = 'SELECT * FROM projects';
  const params = [];
  if (toifa) { sql += ' WHERE toifa = $1'; params.push(toifa); }
  sql += ' ORDER BY created_at DESC';
  const result = await db.query(sql, params);
  res.json(result.rows);
});

// Bitta loyiha tafsilotlari
app.get('/api/projects/:id', async (req, res) => {
  const r = await db.query('SELECT * FROM projects WHERE id = $1', [req.params.id]);
  if (r.rows.length === 0) return res.status(404).json({ xato: 'Topilmadi' });
  res.json(r.rows[0]);
});

// Mijoz so'rovini qabul qilish
app.post('/api/requests', async (req, res) => {
  const { ism, telefon, email, service_id, xabar, hisob_narx } = req.body;
  if (!ism || !telefon) {
    return res.status(400).json({ xato: 'Ism va telefon majburiy' });
  }
  await db.query(
    `INSERT INTO requests (ism, telefon, email, service_id, xabar, hisob_narx)
     VALUES ($1, $2, $3, $4, $5, $6)`,
    [ism, telefon, email, service_id, xabar, hisob_narx]
  );
  res.status(201).json({ natija: 'Sorov qabul qilindi' });
});

app.listen(3000, () => console.log('Server 3000-portda ishlamoqda'));'''
    for ln in api_code.split("\n"):
        code_line(ln if ln.strip() else "\u00a0")


if __name__ == "__main__":
    import build_docx
    fill()
    build_docx.build("Juraboyev Komronbek Qurilish kompaniyasi web sayti.docx")
