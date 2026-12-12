import sys, os
from zb import *

DIKIDI = 'https://beauty.dikidi.net/record/376353'
CDN = 'https://static.tildacdn.com/'
OUT = os.path.dirname(__file__) + '/json'
os.makedirs(OUT, exist_ok=True)


def about():
    b = Builder(gap=70)
    top = b.group(None, gap=28, wmode='fixed', name='Intro')
    overline(b, top, 'О студии')
    heading(b, top, 'Студия массажа и СПА в самом сердце Томска, где продумана каждая деталь',
            size={1200: 46, 960: 40, 640: 34, 360: 28})
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 80, 960: 50, 640: 40}, wmode='fixed',
                  name='Photo + facts', align={1200: 'center', 640: 'flex-start'} if False else 'center')
    b.image(row, CDN + 'tild3338-6336-4830-a561-623664306134/RAD_4580-2_2.jpg',
            {1200: 560, 960: 430, 640: 600, 480: 440, 360: 320}, {1200: 640, 960: 520, 640: 420, 480: 320, 360: 260},
            wmode='fixed', radius=4, anim='fadein', name='Фото студии')
    facts = b.group(row, gap=0, wmode='fill', name='Facts')
    items = [('Ежедневно', '10:00 — 21:00, без выходных'),
             ('8 мастеров', 'С медицинским и спортивным образованием'),
             ('Лицензия', 'На медицинскую деятельность'),
             ('Центр Томска', 'ул. Вершинина, 17А')]
    for i, (t, d) in enumerate(items):
        it = b.group(facts, gap=8, padding='26 0 26 0', name=f'Факт {i+1}')
        b.line(it)
        b.text(it, t, {1200: 28, 960: 24, 360: 22}, weight=300, lh=1.2, anim=('fadeinup', 0.1 * i))
        b.text(it, d, {1200: 16, 360: 15}, color=MUTED, weight=400, lh=1.5, anim=('fadeinup', 0.1 * i + 0.05))
    return b


SERVICES = [
    ('Классический массаж', 'Комплексное оздоровление и повышение работоспособности'),
    ('Лечебный массаж', 'Лечение и профилактика заболеваний'),
    ('Лимфодренажный массаж', 'Стимуляция лимфотока и снятие отёчности'),
    ('Антицеллюлитный массаж', 'Коррекция фигуры'),
    ('Спортивный массаж', 'Подготовка и восстановление мышц до и после тренировок'),
    ('Массаж лица', 'Улучшение внешнего вида кожи лица'),
    ('Релаксирующий массаж', 'Расслабление тела и нервной системы'),
    ('LPG (ЛПЖ) массаж', 'Аппаратный массаж с вакуумом и роликами, проводится по костюму'),
    ('Парный массаж', 'Время вдвоём: массаж для двоих в одном кабинете'),
    ('Фитобочка', 'Прогревание тела паром'),
    ('Инфракрасная сауна', 'Мягкое и глубокое прогревание тела'),
    ('Гидромассажная ванна', 'Расслабление, ароматерапия и водный массаж'),
]


def services():
    b = Builder(gap=60)
    head = b.group(None, direction={1200: 'row', 640: 'column'}, gap=30, wmode='fixed', justify='space-between',
                   align={1200: 'flex-end', 640: 'flex-start'}, name='Head')
    hl = b.group(head, gap=24, width={1200: 700, 960: 560, 640: 600, 480: 440, 360: 320}, wmode={1200: 'fixed', 640: 'fill'}, name='Title')
    overline(b, hl, 'Что мы предлагаем')
    heading(b, hl, 'Массаж и СПА-процедуры')
    b.button(head, 'Записаться онлайн', DIKIDI, width=250, anim=('fadeinup', 0.2))
    grid = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 60, 960: 40, 640: 0}, wmode='fixed', name='List')
    cols = [b.group(grid, gap=0, wmode='fill', name=f'Col {c+1}') for c in range(2)]
    half = (len(SERVICES) + 1) // 2
    for i, (t, d) in enumerate(SERVICES):
        col = cols[0] if i < half else cols[1]
        it = b.group(col, gap=0, name=f'Услуга {i+1}')
        b.line(it)
        row = b.group(it, direction='row', gap=24, padding='26 0 26 0', align='flex-start', name='Row')
        b.text(row, f'{i+1:02d}', {1200: 13}, color=MUTED, weight=500, ls=2, width=36, wmode='fixed', lh=2,
               anim=('fadein', 0.05 * (i % half)))
        tx = b.group(row, gap=8, name='Text')
        b.text(tx, t, {1200: 24, 960: 22, 360: 20}, weight=300, lh=1.25, anim=('fadeinup', 0.05 * (i % half)))
        b.text(tx, d, {1200: 15, 360: 14}, color=MUTED, weight=400, lh=1.5, anim=('fadeinup', 0.05 * (i % half) + 0.05))
    return b



PRICES = [
    ('Ручной массаж', [
        ('Массаж 30 мин', 'массаж по зонам', '2 100 ₽'),
        ('Массаж 45 мин', 'массаж по зонам', '2 500 ₽'),
        ('Массаж 60 мин', 'задняя поверхность тела + кисти и стопы', '3 100 ₽'),
        ('Массаж 90 мин', 'всё тело с обеих сторон + голова + кисти + стопы', '3 700 ₽'),
        ('Массаж 120 мин', 'всё тело с двух сторон + голова + кисти + стопы + лицо', '4 300 ₽'),
        ('Парный массаж 60 / 90 / 120 мин', 'за двоих', '6 200 / 7 400 / 8 600 ₽')]),
    ('Аппаратный массаж', [
        ('LPG (ЛПЖ) массаж 30 / 45 мин', '', '2 100 / 2 500 ₽'),
        ('Аренда LPG (ЛПЖ) костюма', '', '200 ₽'),
        ('Персональный LPG (ЛПЖ) костюм', '', '900 ₽')]),
    ('СПА-добавки', [
        ('Горячая свеча для массажа', '', '600 ₽'), ('Парафинотерапия рук или стоп', '', '600 ₽'),
        ('Маска для лица', '', '600 ₽'), ('Горячие камни', '', '600 ₽'), ('Обёртывание', '', '1 100 ₽'),
        ('Скрабирование', '', '1 000 ₽'), ('Фитобочка', '', '800 ₽'), ('Инфракрасная сауна', '', '800 ₽'),
        ('Ванна с гидромассажем', '', '1 200 ₽')]),
    ('Абонементы −15%', [
        ('10 сеансов по 30 мин', 'вместо 21 000 ₽', '17 850 ₽'), ('10 сеансов по 45 мин', 'вместо 25 000 ₽', '21 250 ₽'),
        ('10 сеансов по 60 мин', 'вместо 31 000 ₽', '26 350 ₽'), ('10 сеансов по 90 мин', 'вместо 37 000 ₽', '31 450 ₽'),
        ('10 сеансов по 120 мин', 'вместо 43 000 ₽', '36 550 ₽')]),
]
COLW = {1200: 550, 960: 425, 640: 600, 480: 440, 360: 320}


def price_list(b, parent, title, rows, k):
    col = b.group(parent, gap=0, width=COLW, wmode='fixed', name=title)
    b.text(col, title, {1200: 26, 960: 24, 360: 22}, weight=300, lh=1.2, anim=('fadeinup', 0.1 * k))
    sp = b.group(col, gap=0, padding='18 0 0 0', name='rows')
    for i, (n, d, p) in enumerate(rows):
        b.line(sp)
        r = b.group(sp, direction='row', gap=20, padding='16 0 16 0', justify='space-between', align='flex-start', name='row')
        nt = b.group(r, gap=4, name='name')
        b.text(nt, n, {1200: 16, 360: 15}, color=CREAM, weight=400, lh=1.4)
        if d:
            b.text(nt, d, {1200: 13}, color=MUTED, weight=400, lh=1.4)
        b.text(r, p, {1200: 16, 360: 15}, color=CREAM, weight=500, lh=1.4, width={1200: 210, 960: 180, 360: 130}, wmode='fixed', align='right')


def prices():
    b = Builder(bg=NIGHT, gap=60)
    head = b.group(None, gap=24, wmode='fixed', name='Head')
    overline(b, head, 'Стоимость')
    heading(b, head, 'Цены на услуги')
    for pair in (PRICES[:2], PRICES[2:]):
        row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 60, 960: 50, 640: 60}, wmode='fixed',
                      align='flex-start', name='Row')
        for k, (t, rows) in enumerate(pair):
            price_list(b, row, t, rows, k)
    b.button(None, 'Записаться онлайн', DIKIDI, width=250, anim='fadeinup')
    return b


SPA_IMG = ['tild6638-3239-4235-b636-333262383262/444.jpg', 'tild3661-3133-4962-b435-633032643638/Instagram_post_-_902.png',
           'tild3663-3362-4137-b334-343365386234/Instagram_post_-_901.png', 'tild6132-6139-4132-b133-376332366636/88544.jpg',
           'tild3461-6535-4439-a330-373562666436/IMG_1393_1.png', 'tild6536-3438-4661-b163-353137376639/96432.jpg',
           'tila3435-6438-4162-a531-396665316262/30.png', 'tild3936-3935-4434-b038-613339353264/IMG_1401_1.png',
           'tild3065-6639-4161-b463-653931353839/Instagram_post_-_19.png', 'tild3433-3939-4436-a131-396264376337/Instagram_post_-_20.png',
           'tild6534-6337-4532-b039-323465343538/Group_151.png']
SPA = [
    ('СПА-программа для лица', '60 мин', '3 100 ₽', 'очищение · массаж лица · массаж шеи и декольте · массаж головы · маска для лица · крем для лица · отдых и чай'),
    ('Акваспа для волос', '90 мин', '4 000 ₽', 'акватерапия · массаж головы · массаж шейно-воротниковой зоны · мытьё волос, скрабирование, маска и спрей · парафинотерапия рук · сушка волос · отдых и чай'),
    ('Акваспа для лица и волос', '120 мин', '5 000 ₽', 'акватерапия · массаж лица · массаж головы · массаж шейно-воротниковой зоны · мытьё волос, скрабирование, маска и спрей · маска для лица · парафинотерапия рук · сушка волос · отдых и чай'),
    ('Массаж горячими камнями', '60 / 90 мин', '3 500 / 4 000 ₽', 'массаж всего тела по маслу с применением горячих камней · отдых и чай'),
    ('СПА для любимой женщины', '120 мин', '4 500 ₽', 'релаксирующий массаж тела с горячей свечой (60 мин) · массаж лица · маска для лица · крем для лица · массаж головы · отдых и чай'),
    ('СПА-программа для мужчин', '120 мин', '4 500 ₽', 'инфракрасная сауна · массаж всего тела с глубокой проработкой мышц (90 мин) · массаж горячими камнями · отдых и чай'),
    ('Манговое СПА', '120 мин', '5 000 ₽', 'манговая ванна · скрабирование манговым скрабом · массаж по манговому крему-обёртыванию (60 мин) · манговое обёртывание · отдых с чаем и манговым угощением'),
    ('Шоколадное СПА', '120 мин', '5 000 ₽', 'фитобочка · скрабирование шоколадным скрабом · массаж с растопленным шоколадом (60 мин) · отдых и чай'),
    ('Кокосовое СПА', '120 мин', '5 000 ₽', 'кокосовая ванна с гидромассажем · скрабирование кокосовым скрабом · массаж по кокосовому маслу (60 мин) · отдых, кокосовый чай и батончик «Баунти»'),
    ('Кедровое СПА', '120 мин', '5 000 ₽', 'фитобочка · скрабирование кедровым скрабом · массаж по кедровому маслу (60 мин) · отдых, травяной чай и кедровые конфеты'),
    ('СПА-программа «Антистресс»', '90 мин', '4 000 ₽', 'магниевая ванна с гидромассажем · релаксирующий массаж тела (60 мин) · отдых, ромашковый чай и орехи'),
]
CARDW = {1200: 366, 960: 280, 640: 600, 480: 440, 360: 320}


def spa():
    b = Builder(bg=NIGHT, gap=60)
    head = b.group(None, gap=24, wmode='fixed', name='Head')
    overline(b, head, 'СПА-программы')
    heading(b, head, 'Ритуалы, после которых<br>хочется остаться ещё')
    rows = b.group(None, gap={1200: 30, 640: 30}, wmode='fixed', name='Cards')
    grid = None
    for i, (t, dur, price, items) in enumerate(SPA):
        if i % 3 == 0:
            grid = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 30, 960: 30, 640: 30}, align='stretch', name='row')
        c = b.group(grid, gap=0, width=CARDW, wmode='fixed', bg=CARD, radius=4, name=t)
        b.image(c, CDN + SPA_IMG[i], CARDW, {1200: 250, 960: 200, 640: 340, 480: 260, 360: 220}, wmode='fill',
                anim=('fadein', 0.08 * (i % 3)))
        body = b.group(c, gap=14, padding='28 26 30 26', name='body')
        b.text(body, t, {1200: 23, 360: 21}, weight=300, lh=1.25, anim=('fadeinup', 0.08 * (i % 3)))
        b.text(body, f'{dur}  ·  {price}', {1200: 14}, color=CREAM, weight=500, ls=1, anim=('fadeinup', 0.08 * (i % 3)))
        b.text(body, items, {1200: 14}, color=MUTED, weight=400, lh=1.6)
        btns = b.group(body, direction={1200: 'row', 960: 'column', 640: 'row', 360: 'column'}, gap=12, padding='10 0 0 0', name='btns')
        b.button(btns, 'Записаться', DIKIDI, width=140, height=44, filled=True)
        b.button(btns, 'Сертификат', '#cert', width=140, height=44)
    return b


TEAM_IMG = ['tild6335-6134-4761-b436-323465646232/IMG_3472_2.jpg', 'tild6162-3734-4532-b262-353437366561/IMG_3455.jpg',
            'tild3131-3661-4861-a466-393039383166/Instagram_post_-_26.PNG', 'tild6638-6261-4563-a135-306662313766/IMG_9246_2.png',
            'tild3439-3431-4435-b864-323538663565/IMG_0795.jpg', 'tild3663-3661-4833-b166-663531356533/Instagram_post_-_20.png',
            'tild6134-6636-4064-a562-326632653666/IMG_3454.jpg', 'tild3930-6465-4164-b462-373234346139/zAG7-y6zsg9RwXWoU4m4.jpg',
            'tild3632-3734-4962-b938-613761396236/exec-37e8ca34-8e44-4.png']
TEAM = [
    ('Александр', 'Медицинское образование, опыт более 6 лет', 'Активный захват мышц: эффективно снимает спазмы, напряжение и усталость.'),
    ('Елена', 'Медицинское образование, опыт более 6 лет', 'Глубокие и интенсивные техники. Снимет зажимы и разомнёт даже самые «деревянные» мышцы.'),
    ('Николай', 'Дипломированный массажист, в профессии более 22 лет', 'Немецкая школа массажа, много лет работал в Германии. Автор техники коррекции фигуры.'),
    ('Екатерина', 'Медицинское образование, опыт более 2 лет', 'Особенно любит расслабляющий массаж: он помогает телу восстановиться, а голове отдохнуть от суеты.'),
    ('Мария', 'Высшее медицинское образование, опыт более 3 лет', 'Детский хирург по основной профессии. Доказательный подход и глубокое знание анатомии.'),
    ('Александра', 'Высшее спортивное образование, опыт более 2 лет', 'Более 15 лет в спорте. Интенсивный глубокий массаж с акцентом на проблемные зоны.'),
    ('Елизавета', 'Высшее медицинское образование, опыт более 2 лет', 'Релаксирующие массажи: широкие обхватывающие движения, которые расслабляют тело и разум.'),
    ('Софья', 'Медицинское образование, опыт более 7 лет', 'Работает с болью в спине и шее, усталостью от сидячей работы или работы на ногах.'),
]
TW = {1200: 267, 960: 202, 640: 285, 480: 210, 360: 150}


def team():
    b = Builder(bg=NIGHT, gap=70)
    head = b.group(None, gap=24, wmode='fixed', name='Head')
    overline(b, head, 'Специалисты')
    heading(b, head, 'Руки, которым доверяют')
    f = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 80, 960: 50, 640: 36}, wmode='fixed', align='center', name='Founder')
    b.image(f, CDN + TEAM_IMG[0], {1200: 460, 960: 380, 640: 600, 480: 440, 360: 320},
            {1200: 560, 960: 470, 640: 640, 480: 520, 360: 400}, wmode='fixed', radius=4, anim='fadein', name='Анна')
    ft = b.group(f, gap=20, name='quote')
    b.text(ft, 'Основатель и руководитель студии', {1200: 13}, color=MUTED, weight=500, ls=3, upper=True, anim='fadeinup')
    b.text(ft, 'Анна', {1200: 40, 360: 32}, weight=300, lh=1.1, anim=('fadeinup', 0.1))
    b.text(ft, '«Для меня „Массажная мастерская“ — не просто работа, это моя жизнь. В этот проект я вложила часть своей души и старалась продумать всё до мелочей, чтобы ваше пребывание в студии было максимально комфортным.»',
           {1200: 22, 960: 20, 360: 18}, color=SOFT, weight=300, lh=1.55, anim=('fadeinup', 0.2))
    b.text(ft, 'Ждём вас в Массажной мастерской!', {1200: 16}, color=MUTED, weight=400, lh=1.5, anim=('fadeinup', 0.3))
    rows = b.group(None, gap={1200: 50, 640: 40}, wmode='fixed', name='Team')
    for i, (n, role, bio) in enumerate(TEAM):
        if i % 4 == 0:
            row4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 30, 960: 30, 640: 40, 360: 30}, align='flex-start', name='row')
        if i % 2 == 0:
            pair = b.group(row4, direction='row', gap={1200: 30, 960: 30, 640: 30, 480: 20, 360: 20}, align='flex-start', name='pair')
        c = b.group(pair, gap=12, width=TW, wmode='fixed', name=n)
        b.image(c, CDN + TEAM_IMG[i + 1], TW, {1200: 340, 960: 260, 640: 360, 480: 270, 360: 200}, wmode='fill', radius=4,
                anim=('fadein', 0.08 * (i % 4)))
        b.text(c, n, {1200: 24, 360: 22}, weight=300, lh=1.2, anim=('fadeinup', 0.08 * (i % 4)))
        b.text(c, role, {1200: 13}, color=CREAM, weight=500, lh=1.45)
        b.text(c, bio, {1200: 14}, color=MUTED, weight=400, lh=1.55)
    return b


def section_head(over, title, btn=None, link=None, pad=(120, 20, 50, 20)):
    b = Builder(bg=NIGHT, pad=pad, pad_m=(80, 20, 30, 20), gap=30)
    head = b.group(None, direction={1200: 'row', 640: 'column'}, gap=30, wmode='fixed', justify='space-between', align={1200: 'flex-end', 640: 'flex-start'}, name='Head')
    hl = b.group(head, gap=24, width={1200: 760, 960: 600, 640: 600, 480: 440, 360: 320}, wmode={1200: 'fixed', 640: 'fill'}, name='Title')
    overline(b, hl, over)
    heading(b, hl, title)
    if btn:
        b.button(head, btn, link, width=250, anim=('fadeinup', 0.2))
    return b


def cert_head():
    b = section_head('Подарочные сертификаты', 'Массаж — подарок,<br>который точно понравится', 'Выбрать сертификат', '#certorder')
    return b


def reviews_head():
    return section_head('Отзывы', 'Что говорят гости', 'Больше отзывов', '#popup:embedcode')


GAL = ['tild6437-3366-4135-b239-623563373435/0005.jpg', 'tild6634-3730-4365-a232-623664363836/646625.jpg',
       'tild3131-3839-4234-b962-613336343661/novoselovphoto_0050.jpg', 'tild3534-6263-4166-b566-363764353039/novoselovphoto_0002.jpg',
       'tild3435-6539-4566-b436-313134376163/novoselovphoto_0011_.jpg', 'tild3663-3534-4433-b136-393139623962/novoselovphoto_0065.jpg',
       'tild3831-6266-4837-a663-633433613762/novoselovphoto_0031.jpg', 'tild6162-6334-4166-a136-663062353063/0029.jpeg']


def gallery():
    b = Builder(bg=NIGHT, gap=50)
    head = b.group(None, gap=24, wmode='fixed', name='Head')
    overline(b, head, 'Наша студия')
    heading(b, head, 'Пространство, где время замедляется')
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap=20, wmode='fixed', align='flex-start', name='Mosaic')
    colw = {1200: 373, 960: 286, 640: 600, 480: 440, 360: 320}
    hs = [[480, 300], [300, 480], [480, 300]]
    hm = {640: 380, 480: 290, 360: 220}
    k = 0
    for c in range(3):
        col = b.group(row, gap=20, width=colw, wmode='fixed', name=f'col{c+1}')
        for h in hs[c]:
            hh = {1200: h, 960: int(h * 0.78)}
            hh.update(hm)
            b.image(col, CDN + GAL[k], colw, hh, wmode='fill', radius=4, anim=('fadein', 0.1 * c))
            k += 1
    return b


def license_block():
    b = Builder(bg=NIGHT, pad=(80, 20, 80, 20), gap=24)
    g = b.group(None, gap=18, wmode='fixed', align='center', name='License')
    b.line(g)
    b.text(g, 'Имеются противопоказания, необходима консультация специалиста', {1200: 30, 960: 26, 640: 22, 360: 18},
           color=MUTED, weight=300, lh=1.3, ls=1, upper=True, align='center', anim='fadein')
    b.text(g, 'Лицензия на осуществление медицинской деятельности № Л041-01043-70/00361045 от 29.03.2021',
           {1200: 13}, color=MUTED, weight=400, lh=1.5, align='center', link='https://static.tildacdn.com/tild6363-3131-4035-a137-643530636239/0053_1.png')
    b.line(g)
    return b


def contacts():
    b = Builder(bg=NIGHT, gap=60, pad=(120, 20, 60, 20))
    head = b.group(None, gap=24, wmode='fixed', name='Head')
    overline(b, head, 'Контакты')
    heading(b, head, 'Ждём вас в Массажной мастерской')
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 40, 640: 30}, wmode='fixed', align='flex-start', name='Info')
    cols = [('Адрес', 'г. Томск,<br>ул. Вершинина, 17А', None), ('Телефон для записи', '+7 (953) 921-23-23', 'tel:+79539212323'),
            ('Режим работы', 'Ежедневно<br>с 10:00 до 21:00', None),
            ('Мы на связи', '<a href="https://t.me/Massagemasterskaya_bot" style="color:inherit">Telegram</a><br><a href="https://vk.com/mmassage_tomsk" style="color:inherit">ВКонтакте</a><br><a href="https://max.ru/id7024044722_bot" style="color:inherit">Max</a>', None)]
    for i, (t, v, link) in enumerate(cols):
        c = b.group(row, gap=14, name=t)
        b.line(c)
        b.text(c, t, {1200: 13}, color=MUTED, weight=500, ls=3, upper=True, anim=('fadeinup', 0.08 * i))
        b.text(c, v, {1200: 22, 960: 20, 360: 20}, weight=300, lh=1.45, link=link, anim=('fadeinup', 0.08 * i + 0.05))
    btns = b.group(None, direction={1200: 'row', 480: 'column'}, gap=16, wmode='fixed', name='Buttons')
    b.button(btns, 'Записаться онлайн', DIKIDI, width=250, filled=True)
    b.button(btns, 'Позвонить', 'tel:+79539212323', width=250)
    return b


def footer():
    b = Builder(bg=NIGHT, pad=(50, 20, 50, 20), gap=30)
    b.line(None)
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap=30, wmode='fixed', justify='space-between', align='flex-start', name='Footer')
    b.text(row, 'ООО «Эпицентр»<br>ОГРН 1197031055044 · ИНН 7024044722', {1200: 13}, color=MUTED, weight=400, lh=1.6, wmode='fixed',
           width={1200: 500, 640: 600, 480: 440, 360: 320})
    b.text(row, '<a href="/policy" style="color:inherit">Политика обработки персональных данных</a><br><a href="/page37284441.html" style="color:inherit">Вакансии</a>',
           {1200: 13}, color=MUTED, weight=400, lh=1.6, wmode='fixed', width={1200: 400, 640: 600, 480: 440, 360: 320})
    return b


if __name__ == '__main__':
    for name in sys.argv[1:]:
        b = globals()[name]()
        open(f'{OUT}/{name}.json', 'w').write(b.json())
        print(name, len(b.els), 'els', len(b.groups), 'groups')
