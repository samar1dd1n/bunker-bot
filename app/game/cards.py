"""Bunker o'yini kartalari. Har bir element: (uz, ru, en)."""

LANGS = ("uz", "ru", "en")

PROFESSIONS = [
    ("Shifokor-jarroh", "Врач-хирург", "Surgeon"),
    ("Hamshira", "Медсестра", "Nurse"),
    ("Dasturchi", "Программист", "Programmer"),
    ("Elektrik", "Электрик", "Electrician"),
    ("Santexnik", "Сантехник", "Plumber"),
    ("Dehqon", "Фермер", "Farmer"),
    ("Oshpaz", "Повар", "Chef"),
    ("Harbiy ofitser", "Военный офицер", "Military officer"),
    ("O'qituvchi", "Учитель", "Teacher"),
    ("Psixolog", "Психолог", "Psychologist"),
    ("Muhandis-quruvchi", "Инженер-строитель", "Civil engineer"),
    ("Kimyogar", "Химик", "Chemist"),
    ("Biolog", "Биолог", "Biologist"),
    ("Veterinar", "Ветеринар", "Veterinarian"),
    ("Aktyor", "Актёр", "Actor"),
    ("Bloger", "Блогер", "Blogger"),
    ("Advokat", "Адвокат", "Lawyer"),
    ("Mexanik", "Механик", "Mechanic"),
    ("Sartarosh", "Парикмахер", "Barber"),
    ("Ruhoniy", "Священник", "Priest"),
    ("Futbolchi", "Футболист", "Football player"),
    ("Tikuvchi", "Швея", "Tailor"),
    ("Bankir", "Банкир", "Banker"),
    ("Uchuvchi", "Пилот", "Pilot"),
    ("Geolog", "Геолог", "Geologist"),
    ("Siyosatchi", "Политик", "Politician"),
    ("Musiqachi", "Музыкант", "Musician"),
    ("Qutqaruvchi (FVV)", "Спасатель (МЧС)", "Rescue worker"),
    ("Farmatsevt", "Фармацевт", "Pharmacist"),
    ("Ishsiz", "Безработный", "Unemployed"),
]

HEALTH = [
    ("Mutlaqo sog'lom", "Полностью здоров", "Perfectly healthy"),
    ("Mutlaqo sog'lom", "Полностью здоров", "Perfectly healthy"),
    ("Astma", "Астма", "Asthma"),
    ("Qandli diabet", "Сахарный диабет", "Diabetes"),
    ("Allergiya (yong'oqqa)", "Аллергия (на орехи)", "Nut allergy"),
    ("Ko'zi yomon ko'radi", "Плохое зрение", "Poor eyesight"),
    ("Yuqori qon bosimi", "Гипертония", "High blood pressure"),
    ("Depressiya", "Депрессия", "Depression"),
    ("Uyqusizlik", "Бессонница", "Insomnia"),
    ("Bir qo'li yo'q", "Нет одной руки", "Missing one arm"),
    ("Kar (eshitmaydi)", "Глухой", "Deaf"),
    ("Semizlik", "Ожирение", "Obesity"),
    ("Homilador (3-oy)", "Беременность (3 месяц)", "Pregnant (3rd month)"),
    ("Bepushtlik", "Бесплодие", "Infertility"),
    ("Migren", "Мигрень", "Migraine"),
    ("Epilepsiya", "Эпилепсия", "Epilepsy"),
    ("Kuchli immunitet", "Сильный иммунитет", "Strong immune system"),
    ("Sport bilan shug'ullanadi, juda baquvvat", "Спортсмен, очень вынослив", "Athletic, very fit"),
    ("Chekishga qaram", "Зависимость от курения", "Nicotine addiction"),
    ("Yurak yetishmovchiligi", "Сердечная недостаточность", "Heart failure"),
]

HOBBIES = [
    ("Ovchilik", "Охота", "Hunting"),
    ("Baliq ovlash", "Рыбалка", "Fishing"),
    ("Shaxmat", "Шахматы", "Chess"),
    ("Bog'dorchilik", "Садоводство", "Gardening"),
    ("Pazandachilik", "Кулинария", "Cooking"),
    ("Gitara chalish", "Игра на гитаре", "Playing guitar"),
    ("Kompyuter o'yinlari", "Компьютерные игры", "Video games"),
    ("Boks", "Бокс", "Boxing"),
    ("Yoga", "Йога", "Yoga"),
    ("Kitob o'qish", "Чтение книг", "Reading"),
    ("Tog'ga chiqish", "Альпинизм", "Mountaineering"),
    ("Tikish va to'qish", "Шитьё и вязание", "Sewing and knitting"),
    ("Radio-havaskorlik", "Радиолюбительство", "Ham radio"),
    ("Duradgorlik", "Столярное дело", "Woodworking"),
    ("Raqs", "Танцы", "Dancing"),
    ("Birinchi tibbiy yordam kurslari", "Курсы первой помощи", "First aid courses"),
    ("Kosmos va astronomiya", "Астрономия", "Astronomy"),
    ("Sehrgarlik (fokuslar)", "Фокусы", "Magic tricks"),
    ("Qo'l jangi (karate)", "Карате", "Karate"),
    ("Tarix", "История", "History"),
]

PHOBIAS = [
    ("Qorong'ulikdan qo'rqish", "Боязнь темноты", "Fear of the dark"),
    ("Yopiq joydan qo'rqish (klaustrofobiya)", "Клаустрофобия", "Claustrophobia"),
    ("O'rgimchaklardan qo'rqish", "Арахнофобия", "Fear of spiders"),
    ("Qondan qo'rqish", "Боязнь крови", "Fear of blood"),
    ("Odamlardan qo'rqish", "Социофобия", "Social phobia"),
    ("Baland joydan qo'rqish", "Боязнь высоты", "Fear of heights"),
    ("Sichqonlardan qo'rqish", "Боязнь мышей", "Fear of mice"),
    ("Mikroblardan qo'rqish", "Мизофобия (боязнь микробов)", "Fear of germs"),
    ("Yolg'izlikdan qo'rqish", "Боязнь одиночества", "Fear of being alone"),
    ("Suvdan qo'rqish", "Боязнь воды", "Fear of water"),
    ("Itlardan qo'rqish", "Боязнь собак", "Fear of dogs"),
    ("Olovdan qo'rqish", "Боязнь огня", "Fear of fire"),
    ("Hech narsadan qo'rqmaydi", "Нет фобий", "No phobias"),
    ("Hech narsadan qo'rqmaydi", "Нет фобий", "No phobias"),
    ("Shifokorlardan qo'rqish", "Боязнь врачей", "Fear of doctors"),
]

BAGGAGE = [
    ("Birinchi yordam qutisi", "Аптечка", "First aid kit"),
    ("Ov miltig'i va 20 ta o'q", "Охотничье ружьё и 20 патронов", "Hunting rifle and 20 rounds"),
    ("Bir qop urug'lik", "Мешок семян", "A bag of seeds"),
    ("Noutbuk (internetsiz)", "Ноутбук (без интернета)", "Laptop (no internet)"),
    ("Asboblar to'plami", "Набор инструментов", "Toolbox"),
    ("Gitara", "Гитара", "Guitar"),
    ("Ratsiya (2 dona)", "Рации (2 шт.)", "Walkie-talkies (2)"),
    ("Konserva qutisi (1 oylik)", "Ящик консервов (на месяц)", "Box of canned food (1 month)"),
    ("Suv filtri", "Фильтр для воды", "Water filter"),
    ("Mushuk", "Кошка", "A cat"),
    ("It (ovcharka)", "Собака (овчарка)", "Dog (German shepherd)"),
    ("Quyosh paneli", "Солнечная панель", "Solar panel"),
    ("Pichoq", "Нож", "Knife"),
    ("Qimmatbaho tilla taqinchoqlar", "Золотые украшения", "Gold jewelry"),
    ("Antibiotiklar", "Антибиотики", "Antibiotics"),
    ("Stol o'yinlari to'plami", "Набор настольных игр", "Board games set"),
    ("Kitoblar to'plami (ensiklopediya)", "Энциклопедия", "Encyclopedia set"),
    ("Tovuqlar (3 ta)", "Куры (3 шт.)", "Chickens (3)"),
    ("Benzin generatori", "Бензиновый генератор", "Gasoline generator"),
    ("Bo'sh chamadon", "Пустой чемодан", "An empty suitcase"),
    ("Spirt (5 litr)", "Спирт (5 литров)", "Alcohol (5 liters)"),
    ("Gaz plitasi", "Газовая плитка", "Camping gas stove"),
]

FACTS = [
    ("Ingliz, rus va xitoy tillarini biladi", "Знает английский, русский и китайский", "Speaks English, Russian and Chinese"),
    ("Avval qamoqda o'tirgan", "Сидел в тюрьме", "Has been in prison"),
    ("Mashina va traktor haydashni biladi", "Водит машину и трактор", "Can drive a car and a tractor"),
    ("Juda ko'p ovqat yeydi", "Очень много ест", "Eats a lot"),
    ("Uyqusida gapiradi", "Разговаривает во сне", "Talks in their sleep"),
    ("Yashirincha dori-darmonlar zaxirasini biladi", "Знает, где тайный склад лекарств", "Knows a secret medicine stash"),
    ("Harbiy xizmatni o'tagan", "Служил в армии", "Served in the army"),
    ("Juda yaxshi notiq, hammani ishontira oladi", "Отличный оратор", "Very persuasive speaker"),
    ("Yolg'on gapirishni yaxshi ko'radi", "Любит врать", "A habitual liar"),
    ("5 nafar farzandi bor", "Есть 5 детей", "Has 5 children"),
    ("Survival (omon qolish) kurslarini o'tagan", "Прошёл курсы выживания", "Took survival training"),
    ("Juda baland ovozda xurrak otadi", "Очень громко храпит", "Snores very loudly"),
    ("Qurol bilan ishlashni biladi", "Умеет обращаться с оружием", "Knows how to handle weapons"),
    ("Hech qachon ovqat pishirmagan", "Никогда не готовил", "Has never cooked"),
    ("Yaxshi tikuvchi", "Хорошо шьёт", "Good at sewing"),
    ("Bunker loyihasi chizmalarini ko'rgan", "Видел чертежи бункера", "Has seen the bunker blueprints"),
    ("Juda dangasa", "Очень ленивый", "Very lazy"),
    ("Yetakchilik qobiliyati bor", "Прирождённый лидер", "Natural leader"),
    ("Qon guruhi I (universal donor)", "Первая группа крови (универсальный донор)", "Blood type O- (universal donor)"),
    ("Konfliktli, tez jahli chiqadi", "Конфликтный, вспыльчивый", "Quick-tempered"),
]

GENDERS = [
    ("Erkak", "Мужчина", "Male"),
    ("Ayol", "Женщина", "Female"),
]

CATASTROPHES = [
    {
        "title": ("Yadro urushi", "Ядерная война", "Nuclear war"),
        "text": (
            "Dunyoning yirik shaharlari yadro zarbalaridan vayron bo'ldi. Tashqarida radiatsiya darajasi o'ta yuqori.",
            "Крупные города мира уничтожены ядерными ударами. Снаружи смертельный уровень радиации.",
            "The world's major cities were destroyed by nuclear strikes. Radiation outside is lethal.",
        ),
    },
    {
        "title": ("Pandemiya", "Пандемия", "Pandemic"),
        "text": (
            "Noma'lum virus aholining 90% ini yo'q qildi. Vaksina yo'q, virus havo orqali yuqadi.",
            "Неизвестный вирус уничтожил 90% населения. Вакцины нет, вирус передаётся по воздуху.",
            "An unknown virus wiped out 90% of humanity. No vaccine, it spreads through the air.",
        ),
    },
    {
        "title": ("Zombi apokalipsis", "Зомби-апокалипсис", "Zombie apocalypse"),
        "text": (
            "Odamlar zombiga aylanmoqda. Shaharlar ularga to'la, faqat qalin devorlar ortida xavfsiz.",
            "Люди превращаются в зомби. Города кишат ими, безопасно только за толстыми стенами.",
            "People are turning into zombies. Cities are overrun; only thick walls keep you safe.",
        ),
    },
    {
        "title": ("Meteorit qulashi", "Падение метеорита", "Meteor impact"),
        "text": (
            "Ulkan meteorit Yerga urildi. Osmonni chang qopladi, quyosh nuri kirmaydi, muzlik davri boshlandi.",
            "Огромный метеорит упал на Землю. Небо затянуто пылью, началась ледниковая эпоха.",
            "A giant meteor hit Earth. Dust blocks the sun and a new ice age has begun.",
        ),
    },
    {
        "title": ("Sun'iy intellekt qo'zg'oloni", "Восстание ИИ", "AI uprising"),
        "text": (
            "Sun'iy intellekt insoniyatga qarshi chiqdi. Robotlar va dronlar ko'chalarda odamlarni ovlamoqda.",
            "Искусственный интеллект восстал против людей. Роботы и дроны охотятся на выживших.",
            "AI turned against humanity. Robots and drones hunt survivors in the streets.",
        ),
    },
    {
        "title": ("Global suv toshqini", "Всемирный потоп", "Global flood"),
        "text": (
            "Muzliklar eridi, okean sathi keskin ko'tarildi. Quruqlikning katta qismi suv ostida qoldi.",
            "Ледники растаяли, уровень океана резко поднялся. Большая часть суши под водой.",
            "The ice caps melted and sea levels surged. Most land is under water.",
        ),
    },
    {
        "title": ("Supervulqon otilishi", "Извержение супервулкана", "Supervolcano eruption"),
        "text": (
            "Supervulqon otildi. Havo zaharli kul bilan to'lgan, ekinlar nobud bo'ldi.",
            "Произошло извержение супервулкана. Воздух полон ядовитого пепла, урожай погиб.",
            "A supervolcano erupted. The air is full of toxic ash and crops have died.",
        ),
    },
    {
        "title": ("O'zga sayyoraliklar bosqini", "Вторжение пришельцев", "Alien invasion"),
        "text": (
            "O'zga sayyoraliklar Yerni bosib oldi va odamlarni qo'lga olmoqda. Yer yuzida yashirinish qiyin.",
            "Пришельцы захватили Землю и забирают людей. На поверхности спрятаться невозможно.",
            "Aliens have invaded Earth and are abducting people. There is nowhere to hide on the surface.",
        ),
    },
]

DURATIONS = [
    ("6 oy", "6 месяцев", "6 months"),
    ("1 yil", "1 год", "1 year"),
    ("2 yil", "2 года", "2 years"),
    ("3 yil", "3 года", "3 years"),
    ("5 yil", "5 лет", "5 years"),
]

BUNKER_FEATURES = [
    ("Oshxona va oziq-ovqat ombori", "Кухня и склад продуктов", "Kitchen and food storage"),
    ("Kichik tibbiy xona", "Небольшой медпункт", "Small medical room"),
    ("Gidroponik ferma", "Гидропонная ферма", "Hydroponic farm"),
    ("Ustaxona va asboblar", "Мастерская с инструментами", "Workshop with tools"),
    ("Qurol-yarog' ombori", "Оружейная комната", "Armory"),
    ("Kutubxona", "Библиотека", "Library"),
    ("Sport zali", "Спортзал", "Gym"),
    ("Radiostansiya", "Радиостанция", "Radio station"),
    ("Suv tozalash tizimi", "Система очистки воды", "Water purification system"),
    ("Dizel generator", "Дизельный генератор", "Diesel generator"),
    ("Kimyo laboratoriyasi", "Химическая лаборатория", "Chemistry lab"),
    ("Kinozal (proyektor va filmlar)", "Кинозал", "Cinema room"),
]

BUNKER_SIZES = [
    ("50 m²", "50 м²", "50 m²"),
    ("80 m²", "80 м²", "80 m²"),
    ("120 m²", "120 м²", "120 m²"),
    ("200 m²", "200 м²", "200 m²"),
]

# Karta turlari tartibi (1-raundda albatta "profession" ochiladi)
ATTRIBUTES = ["profession", "bio", "health", "hobby", "phobia", "baggage", "fact"]


# ======================= Qo'shimcha kartalar (v4) =======================

PROFESSIONS += [
    ("Tamada (to'y boshlovchisi)", "Тамада", "Wedding toastmaster"),
    ("Taksi haydovchisi", "Таксист", "Taxi driver"),
    ("Somsapaz", "Мастер по самсе", "Samsa baker"),
    ("Kosmonavt", "Космонавт", "Astronaut"),
    ("Stomatolog", "Стоматолог", "Dentist"),
    ("Arxeolog", "Археолог", "Archaeologist"),
    ("Asalarichi", "Пчеловод", "Beekeeper"),
    ("Qassob", "Мясник", "Butcher"),
    ("Sudya", "Судья", "Judge"),
    ("Xususiy detektiv", "Частный детектив", "Private detective"),
    ("Payvandchi", "Сварщик", "Welder"),
    ("Novvoy", "Пекарь", "Baker"),
    ("Stend-ap komik", "Стендап-комик", "Stand-up comedian"),
    ("DJ", "Диджей", "DJ"),
    ("Kriptotreyder", "Криптотрейдер", "Crypto trader"),
    ("Talaba (2-kurs)", "Студент (2 курс)", "Student (2nd year)"),
    ("Doya (akusher)", "Акушерка", "Midwife"),
    ("Temirchi", "Кузнец", "Blacksmith"),
    ("Kutubxonachi", "Библиотекарь", "Librarian"),
    ("Nafaqaxo'r", "Пенсионер", "Retiree"),
    ("Fitnes-trener", "Фитнес-тренер", "Fitness coach"),
    ("Hakker", "Хакер", "Hacker"),
    ("Bolalar bog'chasi tarbiyachisi", "Воспитатель детсада", "Kindergarten teacher"),
    ("Kosmetolog", "Косметолог", "Cosmetologist"),
    ("Ekstrasens", "Экстрасенс", "Psychic"),
]

HEALTH += [
    ("Mushuklarga allergiya", "Аллергия на кошек", "Cat allergy"),
    ("Daltonik (ranglarni ajratmaydi)", "Дальтоник", "Color blind"),
    ("Uyqusida yuradi (lunatik)", "Лунатизм", "Sleepwalker"),
    ("Laktozani ko'tara olmaydi", "Непереносимость лактозы", "Lactose intolerant"),
    ("Oyog'i singan (gipsda)", "Сломана нога (в гипсе)", "Broken leg (in a cast)"),
    ("Xotirasi juda zaif", "Очень плохая память", "Very poor memory"),
    ("Gemofiliya", "Гемофилия", "Hemophilia"),
    ("Ko'r", "Слепой", "Blind"),
    ("Yengil shamollash, yo'talyapti", "Лёгкая простуда, кашляет", "Mild cold, coughing"),
    ("Marafonchi, temir sog'liq", "Марафонец, железное здоровье", "Marathon runner, iron health"),
    ("Ipoxondrik (o'zini doim kasal deb o'ylaydi)", "Ипохондрик", "Hypochondriac"),
    ("Qandga qaram (shirinliksiz yasholmaydi)", "Сладкоежка-зависимый", "Sugar addict"),
    ("Tishlari og'riydi", "Болят зубы", "Toothache"),
    ("Doimiy hiqichoq", "Постоянная икота", "Constant hiccups"),
    ("Bel churrasi", "Грыжа позвоночника", "Spinal hernia"),
]

HOBBIES += [
    ("Somsa yeyish bo'yicha chempion", "Чемпион по поеданию самсы", "Samsa eating champion"),
    ("Karaoke", "Караоке", "Karaoke"),
    ("TikTok raqslari", "Танцы в TikTok", "TikTok dances"),
    ("Origami", "Оригами", "Origami"),
    ("Anime", "Аниме", "Anime"),
    ("G'iybat yig'ish", "Сбор сплетен", "Collecting gossip"),
    ("Fitna nazariyalari (Yer yassi)", "Теории заговора (Земля плоская)", "Conspiracy theories (flat Earth)"),
    ("Faqat palov pishirish", "Готовит только плов", "Cooks only plov"),
    ("Parkur", "Паркур", "Parkour"),
    ("Kamondan otish", "Стрельба из лука", "Archery"),
    ("Ilon boqish", "Разведение змей", "Keeping snakes"),
    ("Qo'shiq aytish (ovozi yo'q)", "Пение (без слуха)", "Singing (tone-deaf)"),
    ("Kurash", "Борьба кураш", "Kurash wrestling"),
    ("Dasturlash (Python)", "Программирование на Python", "Python programming"),
    ("Tibbiy seriallar ko'rish", "Смотрит медицинские сериалы", "Watching medical TV shows"),
]

PHOBIAS += [
    ("Masxarabozlardan qo'rqish", "Боязнь клоунов", "Fear of clowns"),
    ("Qaynonadan qo'rqish", "Боязнь тёщи/свекрови", "Fear of mothers-in-law"),
    ("Telefonsiz qolishdan qo'rqish", "Номофобия (без телефона)", "Fear of being without a phone"),
    ("Sukunatdan qo'rqish", "Боязнь тишины", "Fear of silence"),
    ("Qushlardan qo'rqish", "Боязнь птиц", "Fear of birds"),
    ("Momaqaldiroqdan qo'rqish", "Боязнь грозы", "Fear of thunderstorms"),
    ("Ilonlardan qo'rqish", "Боязнь змей", "Fear of snakes"),
    ("Pomidordan qo'rqish", "Боязнь помидоров", "Fear of tomatoes"),
    ("Ayollardan qo'rqish", "Боязнь женщин", "Fear of women"),
    ("Erkaklardan qo'rqish", "Боязнь мужчин", "Fear of men"),
    ("Bolalardan qo'rqish", "Боязнь детей", "Fear of children"),
    ("Mas'uliyatdan qo'rqish", "Боязнь ответственности", "Fear of responsibility"),
]

BAGGAGE += [
    ("Qozon va 10 kg guruch (palov uchun)", "Казан и 10 кг риса (для плова)", "A cauldron and 10 kg of rice (for plov)"),
    ("Karaoke apparati", "Караоке-аппарат", "Karaoke machine"),
    ("Puflanadigan qayiq", "Надувная лодка", "Inflatable boat"),
    ("Teleskop", "Телескоп", "Telescope"),
    ("Bir quti somsa", "Коробка самсы", "A box of samsa"),
    ("Akkumulyatorli drel", "Аккумуляторная дрель", "Cordless drill"),
    ("Velosiped", "Велосипед", "Bicycle"),
    ("Bir qop pista (semechka)", "Мешок семечек", "A bag of sunflower seeds"),
    ("Protivogaz", "Противогаз", "Gas mask"),
    ("Dron", "Дрон", "Drone"),
    ("1000 dollar naqd pul", "1000 долларов наличными", "$1000 in cash"),
    ("TikTok uchun halqa chiroq", "Кольцевая лампа для TikTok", "Ring light for TikTok"),
    ("Arqon (50 metr)", "Верёвка (50 метров)", "Rope (50 m)"),
    ("Tandir (kichik)", "Тандыр (маленький)", "Small tandoor oven"),
    ("Echki", "Коза", "A goat"),
    ("Tug'ruq to'plami", "Набор для родов", "Childbirth kit"),
    ("Bir yashik sovun va shampun", "Ящик мыла и шампуня", "A crate of soap and shampoo"),
    ("Xarita va kompas", "Карта и компас", "Map and compass"),
    ("Pleystation (tok bilan)", "PlayStation (нужно электричество)", "PlayStation (needs power)"),
    ("Dutor", "Дутар", "Dutar (string instrument)"),
]

FACTS += [
    ("Sobiq eri/xotini ham shu bunkerga kelyapti", "Бывший(ая) тоже идёт в этот бункер", "Their ex is also coming to this bunker"),
    ("Palovni zo'r damlaydi", "Готовит лучший плов", "Makes the best plov"),
    ("Kechasi muzlatkichni bo'shatib qo'yadi", "По ночам опустошает холодильник", "Raids the fridge at night"),
    ("Har kuni 2 soat dush qabul qiladi", "Каждый день по 2 часа в душе", "Takes 2-hour showers daily"),
    ("O'yinchilardan birining qarindoshi", "Родственник одного из игроков", "Related to one of the players"),
    ("Qo'lini hech qachon yuvmaydi", "Никогда не моет руки", "Never washes hands"),
    ("Hammaning sirlarini biladi", "Знает секреты всех", "Knows everyone's secrets"),
    ("Shifokor diplomini sotib olgan", "Купил диплом врача", "Bought a medical diploma"),
    ("Kurash bo'yicha sport ustasi", "Мастер спорта по борьбе", "Master of sport in wrestling"),
    ("Telegram kanali bor, 100k obunachi", "Ведёт Telegram-канал на 100k", "Runs a Telegram channel with 100k subscribers"),
    ("Har doim kechikadi", "Всегда опаздывает", "Always late"),
    ("Gipnoz qila oladi", "Умеет гипнотизировать", "Can hypnotize people"),
    ("Bunker kalitini cho'ntagida olib yuribdi", "У него ключ от бункера", "Has the bunker key in their pocket"),
    ("Zombi tishlagan, lekin hali alomat yo'q", "Укушен зомби, но симптомов пока нет", "Bitten by a zombie, no symptoms yet"),
    ("Million dollar qarzi bor", "Должен миллион долларов", "Owes a million dollars"),
    ("Qandolatchi, tort pishiradi", "Кондитер, печёт торты", "Pastry chef, bakes cakes"),
    ("Hammani boshqargisi keladi", "Любит всеми командовать", "Wants to boss everyone around"),
    ("Jamoada ishlay olmaydi", "Не умеет работать в команде", "Can't work in a team"),
    ("Ikki marta o'limdan qolgan", "Дважды чудом выжил", "Survived death twice"),
    ("Mergan, o'q otishda chempion", "Чемпион по стрельбе", "Shooting champion"),
    ("Hamma narsani biladi (bilag'on)", "Всезнайка", "Know-it-all"),
    ("Tug'ruqqa yordam bera oladi", "Умеет принимать роды", "Can deliver babies"),
    ("Uyqusida qo'shiq aytadi", "Поёт во сне", "Sings in their sleep"),
    ("Yolg'on gapirsa, burni qizaradi", "Краснеет, когда врёт", "Blushes when lying"),
    ("Juda xushchaqchaq, hammani kuldiradi", "Душа компании, всех смешит", "Life of the party"),
]

CATASTROPHES += [
    {
        "title": ("Quyosh chaqnashi", "Солнечная вспышка", "Solar flare"),
        "text": (
            "Kuchli quyosh chaqnashi butun dunyoda elektr tarmoqlari va elektronikani yoqib yubordi. Yer yuzida harorat juda baland.",
            "Мощная солнечная вспышка сожгла электросети и электронику по всему миру. На поверхности смертельная жара.",
            "A massive solar flare fried power grids and electronics worldwide. The surface is deadly hot.",
        ),
    },
    {
        "title": ("Gigant hasharotlar", "Гигантские насекомые", "Giant insects"),
        "text": (
            "Laboratoriyadan qochgan mutant hasharotlar it kattaligida bo'lib, ko'chalarda hamma narsani yeb bitirmoqda.",
            "Сбежавшие из лаборатории насекомые-мутанты размером с собаку пожирают всё на улицах.",
            "Mutant insects the size of dogs escaped a lab and are devouring everything in the streets.",
        ),
    },
    {
        "title": ("Kimyoviy zavod portlashi", "Взрыв химзавода", "Chemical plant explosion"),
        "text": (
            "Ulkan kimyo zavodi portladi. Zaharli bulut mintaqani qopladi, toza havo faqat bunker ichida.",
            "Взорвался огромный химзавод. Ядовитое облако накрыло регион, чистый воздух есть только в бункере.",
            "A huge chemical plant exploded. A toxic cloud covers the region; clean air exists only inside the bunker.",
        ),
    },
    {
        "title": ("Butun dunyo bo'ylab zilzilalar", "Глобальные землетрясения", "Global earthquakes"),
        "text": (
            "Yer qobig'i harakatga keldi: kuchli zilzilalar to'xtamayapti, shaharlar vayronaga aylandi.",
            "Земная кора пришла в движение: мощные землетрясения не прекращаются, города в руинах.",
            "The Earth's crust is shifting: powerful earthquakes won't stop and cities lie in ruins.",
        ),
    },
]

BUNKER_FEATURES += [
    ("Hammom (sauna)", "Баня (сауна)", "Sauna"),
    ("Tandir", "Тандыр", "Tandoor oven"),
    ("Karaoke xonasi", "Караоке-комната", "Karaoke room"),
    ("Bolalar xonasi", "Детская комната", "Children's room"),
    ("Qamoq kamerasi (1 kishilik)", "Камера-изолятор (на 1 человека)", "Holding cell (1 person)"),
    ("Garaj va eski mashina", "Гараж и старая машина", "Garage with an old car"),
    ("Shamollatish tizimi yarim buzuq", "Вентиляция работает наполовину", "Half-broken ventilation"),
    ("Hojatxona faqat bitta", "Всего один туалет", "Only one toilet"),
]
