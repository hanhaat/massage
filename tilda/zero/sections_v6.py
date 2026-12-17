"""Variant 6 = client's structure round (Anna, 2026-12-13): based on variant 3 (centred, menu in hero),
LIGHT beige + brown palette, built block by block for her approval. Gilroy only."""
import sys, os
from zb import *
import sections as s1
import sections_v3 as s3

DIKIDI, CDN = s1.DIKIDI, s1.CDN
OUT = os.path.dirname(os.path.abspath(__file__)) + '/json'
# palette from Anna's earthy reference (cream / rust-brown)
# 2026-12-13 Anna: cooler (less pink) beige, more contrast
BEIGE, BEIGE2, CARDL = '#ece0cf', '#e2d5c1', '#f9f7f3'   # vlad 2026-12-16: light blocks = hands-block sand
INK, BROWN, MUT = '#241913', '#6e3b28', '#5c5047'
# 2026-12-13 Anna: alternate dark / light sections (softer jump from the dark hero)
DARK, CREAM_T, TAN, MUT_D = '#2a1e18', '#efe6da', '#c9a27e', '#bfb2a4'
GIS2 = 'https://2gis.ru/tomsk/firm/70000001043751588/tab/reviews'
ABOUT_BG = s1.CDN + s3.SERV_IMG[0]   # placeholder until Anna's hands reference is chosen


def ov(b, p, t, anim='fadein', align='center'):
    return b.text(p, t, {1200: 12}, color=BROWN, weight=500, ls=5, upper=True, align=align, anim=anim)


def big(b, p, t, size=None, anim=('fadeinup', 0.1, 1.2), align='center'):
    return b.text(p, t, size or {1200: 48, 960: 42, 640: 36, 360: 28}, color=INK, weight=300, lh=1.15, align=align, anim=anim)


def head(b, over, title, sub=None, size=None, dark=False):
    h = b.group(None, gap=22, wmode='fixed', align='center',
                width={1200: 900, 960: 800, 640: 600, 480: 440, 360: 320}, name='Head')
    t = ov(b, h, over)
    g = big(b, h, title, size)
    if dark:
        for e in b.els:
            if e['elem_id'] == t:
                e['color'] = TAN
            if e['elem_id'] == g:
                e['color'] = CREAM_T
    if sub:
        b.text(h, sub, {1200: 17, 360: 15}, color=MUT, weight=400, lh=1.6, align='center', anim=('fadeinup', 0.2),
               width={1200: 640, 960: 640, 640: 600, 480: 440, 360: 320}, wmode='fixed')
    return h


HANDS_BG = 'https://static.tildacdn.com/tila6531-3336-4637-a266-323162386335/mm-hands-shadow-2x.jpg'   # vlad 2026-12-15: hands-shadow drawing (client asked for "a drawing", not a photo)
SAND = '#ece0cf'            # matches the hands image edges
ABOUT_PH = [s1.GAL[2], s1.GAL[4]]   # studio photos for "air"; '' = empty placeholder for vlad to fill


def vline(b, parent, h, color, opacity=0.5):
    e = b._box(parent, 1, h, 'fixed', 'fixed')
    e.update({'elem_id': nid(), 'elem_type': 'shape', 'figure': 'rectangle', 'bgcolor': color,
              'opacity': str(opacity), 'borderradius': '0px 0px 0px 0px', 'zindex': b._z()})
    b.els.append(e)


def photo_or_hole(b, parent, src, w, h, br, anim, ph_bg='#d9cbb7'):
    if src:
        return b.image(parent, CDN + src, w, h, wmode='fixed', br=br, anim=anim)
    g = b.group(parent, width=w, wmode='fixed', hmode='fixed', height=h, bg=ph_bg, name='ФОТО — добавить')
    b.groups[-1]['borderradius'] = br


def about():
    # vlad 2026-12-15 (2nd try): clean version like his mock — hands drawing, text + numbers bottom-left, NO photos
    b = Builder(bg=SAND, pad=(60, 20, 80, 20), pad_m=(20, 20, 50, 20), gap=0)   # vlad 2026-12-16: phone top halved
    b.ab.update({'ab_bgimg': HANDS_BG, 'ab_bgsize': 'cover', 'ab_bgposition': 'center center', 'ab_bgattachment': 'scroll',
                 'ab_flexalignitems': 'center'})
    top = b.group(None, direction='row', justify='flex-end', wmode='fixed', width=CW, name='top link')
    b.text(top, '<a href="#services" style="color:inherit;border-bottom:1px solid #241913;padding-bottom:2px">ПОДОБРАТЬ МАССАЖ</a>',
           {1200: 14, 360: 12}, color=INK, weight=500, ls=0.5, upper=False, wmode='fixed', width=200, align='right', anim='fadein')
    # Anna 2026-12-15: too much empty space on top (desktop + phone)
    wrap = b.group(None, wmode='fixed', width=CW, padding='70 0 0 0', name='wrap')
    b.groups[-1].update({'padding-res-960': '60 0 0 0', 'padding-res-640': '25 0 0 0', 'padding-res-480': '20 0 0 0', 'padding-res-360': '18 0 0 0'})
    L = b.group(wrap, gap=22, width={1200: 820, 960: 760, 640: 600, 480: 440, 360: 320}, wmode='fixed', name='text')
    b.text(L, '«Массажная мастерская», Томск', {1200: 14, 360: 12}, color=INK, weight=500, ls=0.5, upper=False, anim='fadein')
    b.text(L, 'Студия массажа и СПА в самом сердце Томска,<br>где продумана каждая деталь', {1200: 32, 960: 30, 640: 28, 360: 23},
           color=INK, weight=400, lh=1.2, anim=('fadeinup', 0.1, 1.2))
    nb = b.group(L, gap=0, name='numbers', wmode='fixed', width={1200: 780, 960: 720, 640: 600, 480: 440, 360: 320})
    nums = [('с 2020', 'года, ежедневно и без выходных'), ('7 000+', 'клиентов за это время'),
            ('8', 'мастеров с медицинским или спортивным образованием'), ('22', 'года — максимальный стаж в команде')]
    for r in range(2):  # 2×2: flex-wrap в Zero не работает, поэтому две строки
        b.line(nb, opacity=0.55, color=INK)
        nr = b.group(nb, direction='row', gap={1200: 14, 360: 8}, align='stretch', name='nums%d' % r, padding='0 0 22 0')
        for j, (n, d) in enumerate(nums[2 * r:2 * r + 2]):
            i = 2 * r + j
            if j:
                vline(b, nr, {1200: 100, 360: 110}, INK, 0.55)
            c = b.group(nr, gap=12, padding='16 0 0 0', name=n, wmode='fixed', width={1200: 370, 960: 340, 640: 285, 480: 205, 360: 150})
            b.text(c, n, {1200: 40, 960: 36, 360: 30}, color=INK, weight=300, lh=1, anim=('fadeinup', 0.12 * i, 1.1))
            b.text(c, d, {1200: 15, 640: 14, 360: 13}, color=MUT, weight=500, lh=1.35, anim=('fadein', 0.12 * i + 0.15))
    return b


# (problem, what it feels like, suitable massages, image index in SERV_IMG / special, link)
PROBLEMS = [
    ('Болит спина или шея', 'Зажимы, скованность, головная боль от напряжения.', 'Лечебный · классический массаж', ('s', 1), DIKIDI),
    ('Много сижу и устаю', 'К вечеру тянет плечи и поясницу, тело просит движения.', 'Классический массаж · массаж 60 мин', ('s', 0), DIKIDI),
    ('Хочу расслабиться', 'Снять стресс, замедлиться и выключить голову.', 'Релаксирующий массаж · горячие камни', ('s', 6), DIKIDI),
    ('Восстановиться после спорта', 'Забитые мышцы, подготовка к нагрузкам и соревнованиям.', 'Спортивный массаж', ('s', 4), DIKIDI),
    ('Отёки и тяжесть в ногах', 'Лёгкость в теле и меньше отёчности.', 'Лимфодренажный массаж · LPG', ('s', 2), DIKIDI),
    ('Коррекция фигуры', 'Подтянуть контуры и улучшить качество кожи.', 'Антицеллюлитный массаж · LPG', ('s', 3), DIKIDI),
    ('Уставшее лицо', 'Отёчность, тусклый цвет, напряжение в мышцах лица.', 'Массаж лица · СПА-программа для лица', ('s', 5), DIKIDI),
    ('Хочу сделать подарок', 'Время для себя, которое приятно дарить.', 'Подарочный сертификат', ('g', 5), '#cert'),
]


# round 4 (Anna): less text, bolder, more visual -> photo tiles with a short bold label
TILES = [('Болит спина и шея', 'Лечебный массаж'), ('Сидячая работа', 'Классический массаж'),
         ('Хочу расслабиться', 'Релакс · горячие камни'), ('После спорта', 'Спортивный массаж'),
         ('Отёки и тяжесть', 'Лимфодренаж · LPG'), ('Коррекция фигуры', 'Антицеллюлитный · LPG'),
         ('Уставшее лицо', 'Массаж лица'), ('Подарок близким', 'Сертификат')]


def problems():
    # vlad's mock 2026-12-15 (Anna liked the heading): dark split block, numbered list left, arch photo right.
    # Native Zero only (no tab switching): each row shows the suitable massage and links to booking.
    b = Builder(bg=DARK, pad=(100, 20, 70, 20), pad_m=(60, 20, 40, 20), gap=40)
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 60, 960: 40, 640: 40}, wmode='fixed', width=CW,
                  justify='space-between', align={1200: 'flex-end', 640: 'flex-start'}, name='row')
    L = b.group(row, gap=22, width={1200: 560, 960: 480, 640: 600, 480: 440, 360: 320}, wmode='fixed', name='list')
    b.text(L, 'Подберём массаж,<br>который нужен вашему телу', {1200: 38, 960: 34, 640: 30, 360: 25}, color=CREAM_T,
           weight=400, lh=1.18, anim=('fadeinup', 0, 1.2))
    b.text(L, 'Не обязательно разбираться в видах массажа. Выберите, что беспокоит, а администратор поможет с процедурой и длительностью.',
           {1200: 17, 360: 15}, color=MUT_D, weight=400, lh=1.55, anim=('fadeinup', 0.1))
    lst = b.group(L, gap=0, padding='14 0 0 0', name='rows')
    for i, ((t, kind), (full, _, _, _, link)) in enumerate(zip(TILES, PROBLEMS)):
        tgt = ' target="_blank"' if link.startswith('http') else ''
        r = b.group(lst, direction={1200: 'row', 480: 'column'}, gap={1200: 16, 480: 4}, justify='space-between',
                    align={1200: 'center', 480: 'flex-start'}, padding='13 4 13 4', name=full)
        b.text(r, f'<a href="{link}"{tgt} style="color:inherit"><span style="color:#c9a27e">{i+1:02d}/</span>&nbsp;&nbsp;{full}</a>',
               {1200: 17, 360: 15}, color=CREAM_T, weight=400, lh=1.3, wmode={1200: 'fixed', 480: 'fill'},
               width={1200: 330, 960: 280, 640: 380, 480: 440, 360: 320}, anim=('fadein', 0.05 * i))
        b.text(r, kind, {1200: 11, 360: 10}, color=TAN, weight=500, ls=1, upper=True, align='right',
               wmode='fixed', width={1200: 190, 960: 180, 640: 200, 480: 440, 360: 320})
        b.els[-1].update({'align-res-480': 'left', 'align-res-360': 'left'})
        b.line(lst, opacity=0.16, color=CREAM_T)
    R = b.group(row, gap=22, width={1200: 440, 960: 380, 640: 600, 480: 440, 360: 320}, wmode='fixed', name='photo')
    b.image(R, CDN + s3.SERV_IMG[1], {1200: 440, 960: 380, 640: 600, 480: 440, 360: 320},
            {1200: 470, 960: 420, 640: 460, 480: 380, 360: 300}, wmode='fixed', br='240px 240px 0px 0px', anim=('fadein', 0.1, 1.4))
    b.text(R, 'Не знаете, что выбрать? Опишите задачу — подскажем процедуру и длительность.', {1200: 15, 360: 14}, color=MUT_D,
           weight=400, lh=1.5, anim=('fadein', 0.2))
    bt = b.group(R, direction={1200: 'row', 480: 'column'}, gap=12, name='btns')
    b.button(bt, 'Записаться', DIKIDI, width=200, filled=True, anim=('fadeinup', 0.2))
    b.button(bt, 'Помочь выбрать', '#popup:myform1', width=210, anim=('fadeinup', 0.25))
    return b


PRICE_BG = BEIGE   # 2026-12-16 vlad: price on light background (cocoa was rejected: two colours only)


def price_head():
    b = Builder(bg=PRICE_BG, pad=(80, 20, 0, 20), pad_m=(60, 20, 0, 20), gap=20)
    big(b, None, 'Прайс')   # Anna 2026-12-15: no «Стоимость» overline
    return b


CW = {1200: 1100, 960: 900, 640: 600, 480: 440, 360: 320}   # compact content width (Anna: side margins)
CARDD = '#35271f'   # card on dark sections


def whyus():
    # vlad's mock 2026-12-15: big outlined numbers, arch photos, staggered columns
    b = Builder(bg=BEIGE, pad=(90, 20, 90, 20), pad_m=(60, 20, 60, 20), gap=40)
    h = b.group(None, gap=18, wmode='fixed', width=CW, name='Head')
    ov(b, h, 'Почему мы', align='left')
    big(b, h, 'Массаж, к которому<br>хочется вернуться', size={1200: 44, 960: 40, 640: 34, 360: 27}, align='left')
    pts = [('Мастера с образованием', 'Медицинское и спортивное образование, стаж в команде до 22 лет.', s1.TEAM_IMG[1]),
           ('Массаж под вашу задачу', 'Уточним, что беспокоит, и подберём процедуру и длительность.', s3.SERV_IMG[1]),
           ('Время только для вас', 'Тихие кабинеты, тёплый свет, отдых и чай после сеанса.', s3.SERV_IMG[5]),
           ('В центре Томска', 'Ул. Вершинина, 17А. Ежедневно с 10:00 до 21:00, онлайн-запись.', s1.GAL[0])]
    TW = {1200: 257, 960: 211, 640: 291, 480: 213, 360: 154}
    TH = {1200: 270, 960: 230, 640: 300, 480: 230, 360: 170}
    rows = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 24, 960: 18, 640: 30}, wmode='fixed', width=CW,
                   align='flex-start', name='Points')
    for k in range(2):
        pair = b.group(rows, direction='row', gap={1200: 24, 960: 18, 640: 18, 480: 14, 360: 12}, align='flex-start', name='pair')
        for q in range(2):
            i = k * 2 + q
            t, d, img = pts[i]
            c = b.group(pair, gap=12, width=TW, wmode='fixed', padding='0 0 0 0' if q == 0 else '44 0 0 0', name=t)
            b.text(c, f'{i+1:02d}', {1200: 44, 360: 32}, color=BROWN, weight=300, lh=1, anim=('fadeinup', 0.1 * i, 1.1))
            b.image(c, CDN + img, TW, TH, wmode='fill', br='200px 200px 0px 0px', anim=('fadein', 0.1 * i + 0.1, 1.3))
            b.text(c, t, {1200: 17, 360: 15}, color=INK, weight=500, lh=1.25, anim=('fadeinup', 0.1 * i + 0.15))
            b.text(c, d, {1200: 14, 360: 12}, color=MUT, weight=400, lh=1.5, anim=('fadein', 0.1 * i + 0.2))
    return b


# vlad 2026-12-16: new master photos (order = s1.TEAM: Александр, Елена, Николай, Екатерина, Мария, Александра, Елизавета, Софья)
_TEAM_CDN = {'alexandr': 'tila3838-6363-4866-a139-343434363063/mm-alexandr.jpg', 'elena': 'tila6266-3263-4139-a132-333463613165/elena.jpg', 'nikolay': 'tila3962-3130-4636-b939-633066353762/mm-nikolay.jpg', 'ekaterina': 'tila3036-3563-4338-b864-393566336132/mm-ekaterina.jpg', 'maria': 'tila3933-6235-4438-b138-333965376332/mm-maria.jpg', 'alexandra': 'tila6466-3465-4461-a335-316138653761/mm-alexandra.jpg', 'elizaveta': 'tila3336-3231-4435-b462-643563363263/mm-elizaveta.jpg', 'sofya': 'tila3663-3462-4437-a161-666437656164/mm-sofya.jpg'}  # Tilda uploads 2026-12-17 (were GitHub)
TEAM_NEW = [_TEAM_CDN[n] and 'https://static.tildacdn.com/' + _TEAM_CDN[n] for n in ['alexandr', 'elena', 'nikolay', 'ekaterina', 'maria', 'alexandra', 'elizaveta', 'sofya']]
STUDIO_NEW = ['https://static.tildacdn.com/tila3135-6330-4334-b563-623833623965/mm-room.jpg', 'https://static.tildacdn.com/tila6139-3139-4734-a435-393262353837/mm-massage.jpg']


def team():
    b = Builder(bg=DARK, pad=(90, 20, 90, 20), pad_m=(60, 20, 60, 20), gap=50)
    head(b, 'Команда', 'Мастера студии', dark=True)
    TW = {1200: 257, 960: 211, 640: 291, 480: 213, 360: 154}
    TH = {1200: 320, 960: 270, 640: 340, 480: 260, 360: 190}
    rows = b.group(None, gap={1200: 36, 640: 28}, wmode='fixed', width=CW, name='Masters')
    for i, (n, role, bio) in enumerate(s1.TEAM):
        if i % 4 == 0:
            r4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 24, 960: 18, 640: 28}, name='row')
        if i % 2 == 0:
            pair = b.group(r4, direction='row', gap={1200: 24, 960: 18, 640: 18, 480: 14, 360: 12}, align='flex-start', name='pair')
        c = b.group(pair, gap=8, width=TW, wmode='fixed', name=n)
        b.image(c, TEAM_NEW[i], TW, TH, wmode='fill', radius=14, anim=('fadein', 0.1 * (i % 4), 1.2))
        b.text(c, n, {1200: 21, 360: 17}, color=CREAM_T, weight=400, lh=1.2, anim=('fadeinup', 0.1 * (i % 4) + 0.1))
        b.text(c, role, {1200: 13, 360: 12}, color=MUT_D, weight=400, lh=1.45)
    bt = b.group(None, direction='row', gap=16, wmode='fixed', justify='center', width={1200: 300, 360: 300}, name='btns')
    b.button(bt, 'Записаться к мастеру', DIKIDI, width=280, anim='fadeinup')
    return b


def reviews_head():
    b = Builder(bg=BEIGE, pad=(90, 20, 30, 20), pad_m=(60, 20, 20, 20), gap=30)
    head(b, 'Отзывы', 'Что говорят гости')
    # vlad 2026-12-14: 2GIS has no free reviews widget -> rating + link to the live 2GIS reviews
    b.text(None, '<span style="color:#6e3b28">★★★★★</span>&nbsp;&nbsp;5,0 в 2ГИС · более 600 отзывов', {1200: 18, 360: 15},
           color=INK, weight=500, lh=1.4, align='center', anim=('fadeinup', 0.15))
    bt = b.group(None, direction={1200: 'row', 480: 'column'}, gap=16, wmode='fixed', justify='center', align='center',
                 width={1200: 560, 960: 560, 640: 560, 480: 440, 360: 320}, name='btns')
    b.button(bt, 'Все отзывы в 2ГИС', GIS2, width=260, filled=True, dark=True, anim=('fadeinup', 0.2))
    b.button(bt, 'Отзывы в Яндекс Картах', '#popup:embedcode', width=280, dark=True, anim=('fadeinup', 0.25))
    return b


def tag(b, parent, txt, dark=True):
    # Tilda autolayout can't size text by content ("hug" overlapped) -> fixed width estimated from the caption length
    w = round(len(txt) * 8.3 + 6)
    g = b.group(parent, direction='row', justify='center', padding='6 12 6 12', bg='#3d2e25' if dark else BEIGE2, radius=999,
                wmode='fixed', width=w + 24, name='tag')
    b.text(g, txt, {1200: 11}, color=TAN if dark else BROWN, weight=500, ls=1, upper=True, wmode='fixed', width=w, align='center')


def spa():
    # vlad's mock 2026-12-15: large 2-column cards (photo, tags, title, contents, price + button); 12th slot = dark "gift" card
    b = Builder(bg=DARK, pad=(100, 20, 100, 20), pad_m=(60, 20, 60, 20), gap=50)
    hd = b.group(None, direction={1200: 'row', 640: 'column'}, justify='space-between', align={1200: 'flex-end', 640: 'flex-start'},
                 gap={1200: 40, 640: 16}, wmode='fixed', width=CW, name='Head')
    hl = b.group(hd, gap=16, wmode='fixed', width={1200: 640, 960: 520, 640: 600, 480: 440, 360: 320}, name='title')
    ov(b, hl, 'СПА-программы', align='left')
    b.els[-1]['color'] = TAN
    b.text(hl, 'Ритуалы для тела и мыслей', {1200: 44, 960: 40, 640: 34, 360: 27}, color=CREAM_T, weight=400, lh=1.15,
           anim=('fadeinup', 0.1, 1.2))
    b.text(hd, 'Программы от 60 до 120 минут. Каждая заканчивается отдыхом и чаем.', {1200: 15, 360: 14}, color=MUT_D, weight=400,
           lh=1.55, wmode='fixed', width={1200: 300, 960: 300, 640: 600, 480: 440, 360: 320}, anim=('fadein', 0.2))
    TW = {1200: 538, 960: 441, 640: 600, 480: 440, 360: 320}
    TH = {1200: 300, 960: 250, 640: 340, 480: 250, 360: 190}
    rows = b.group(None, gap={1200: 24, 640: 20}, wmode='fixed', width=CW, name='Programs')
    items = list(s1.SPA) + [None]
    for i, it in enumerate(items):
        if i % 2 == 0:
            r2 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 24, 960: 18, 640: 20}, align='stretch', name='row')
        if it is None:
            c = b.group(r2, gap=18, width=TW, wmode='fixed', bg='#1d1410', radius=16, padding='30 34 30 34', justify='space-between', name='gift')
            # vlad 2026-12-15: card was taller than the neighbours (their photo+text have no background) -> same height as the photo
            b.groups[-1].update({'heightmode': 'fixed', 'height': str(TH[1200]), 'height-res-960': str(TH[960]), 'heightmode-res-640': 'hug', 'height-res-640': '10'})
            b.text(c, f'{len(s1.SPA)}', {1200: 80, 960: 56, 360: 56}, color=TAN, weight=300, lh=1, anim=('zoomin', 0.1, 1.2))
            tg = b.group(c, gap=18, name='txt')
            b.text(tg, 'программ: от ухода за лицом до манговых, шоколадных и кедровых ритуалов. Любую можно подарить сертификатом.',
                   {1200: 19, 960: 16, 360: 16}, color=CREAM_T, weight=400, lh=1.4, anim=('fadeinup', 0.15))
            b.text(tg, '<a href="#cert" style="color:inherit;border-bottom:1px solid rgba(201,162,126,.6);padding-bottom:3px">Подарить СПА →</a>',
                   {1200: 12}, color=TAN, weight=500, ls=2, upper=True)
            continue
        t, dur, price, sub = it
        c = b.group(r2, gap=0, width=TW, wmode='fixed', name=t)
        b.image(c, CDN + s1.SPA_IMG[i], TW, TH, wmode='fill', radius=16, anim=('fadein', 0.1 * (i % 2), 1.3))
        body = b.group(c, gap=12, padding='18 2 0 2', name='body')
        b.groups[-1].update({'heightmode': 'fixed', 'height': '190', 'height-res-960': '230', 'heightmode-res-640': 'hug', 'height-res-640': '10'})
        tags = b.group(body, direction='row', gap=8, name='tags')
        tag(b, tags, dur)
        tag(b, tags, 'СПА' if 'СПА' in t or 'спа' in t.lower() else 'ритуал')
        line = b.group(body, direction={1200: 'row', 480: 'column'}, gap={1200: 20, 480: 12}, justify='space-between', align='flex-start', name='line')
        L = b.group(line, gap=8, wmode={1200: 'fixed', 480: 'fill'}, width={1200: 350, 960: 270, 640: 420, 480: 440, 360: 320}, name='txt')
        b.text(L, t, {1200: 22, 960: 20, 360: 19}, color=CREAM_T, weight=400, lh=1.2, anim=('fadeinup', 0.1 * (i % 2) + 0.1))
        b.text(L, sub[0].upper() + sub[1:], {1200: 13}, color=MUT_D, weight=400, lh=1.55)
        R = b.group(line, gap=12, align={1200: 'flex-end', 480: 'flex-start'}, wmode='fixed', width={1200: 165, 960: 150, 640: 160, 480: 440, 360: 320}, name='price')
        b.text(R, price, {1200: 19, 960: 17, 360: 18}, color=CREAM_T, weight=400, lh=1.2, align='right')
        b.els[-1].update({'align-res-480': 'left', 'align-res-360': 'left'})
        b.button(R, 'Записаться', DIKIDI, width=140, height=42)
    return b


def cert_head():
    b = Builder(bg=BEIGE, pad=(90, 20, 20, 20), pad_m=(60, 20, 10, 20), gap=30)
    head(b, 'Подарочные сертификаты', 'Подарок, который точно понравится')
    return b


def gallery():
    # vlad's mock 2026-12-15: two staggered photos + short text instead of an 8-photo grid
    b = Builder(bg=DARK, pad=(100, 20, 100, 20), pad_m=(60, 20, 60, 20), gap=30)
    top = b.group(None, wmode='fixed', width=CW, name='Head')
    ov(b, top, 'Наша студия', align='left')
    b.els[-1]['color'] = TAN
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 40, 640: 40}, justify='space-between',
                  align='flex-start', wmode='fixed', width=CW, name='row')
    L = b.group(row, gap=22, padding='0 0 0 100', wmode='fixed', width={1200: 460, 960: 400, 640: 600, 480: 440, 360: 320}, name='left')
    b.groups[-1].update({'padding-res-640': '0 0 0 0'})
    b.image(L, STUDIO_NEW[0], {1200: 300, 960: 260, 640: 300, 480: 260, 360: 220}, {1200: 380, 960: 330, 640: 380, 480: 330, 360: 280},
            wmode='fixed', radius=4, anim=('fadeinup', 0, 1.3))
    b.text(L, 'Тёплые материалы, приглушённый свет и тишина — всё, чтобы вы смогли по-настоящему отдохнуть.',
           {1200: 16, 360: 15}, color=MUT_D, weight=400, lh=1.6, wmode='fixed', width={1200: 300, 960: 260, 640: 300, 480: 300, 360: 300},
           anim=('fadein', 0.2))
    R = b.group(row, gap=22, padding='90 0 0 0', wmode='fixed', width={1200: 460, 960: 400, 640: 600, 480: 440, 360: 320},
                align={1200: 'flex-start', 640: 'flex-end'}, name='right')
    b.groups[-1].update({'padding-res-640': '0 0 0 0'})
    b.image(R, STUDIO_NEW[1], {1200: 420, 960: 360, 640: 420, 480: 340, 360: 280}, {1200: 520, 960: 450, 640: 520, 480: 420, 360: 350},
            wmode='fixed', radius=4, anim=('fadeinup', 0.15, 1.3))
    b.text(R, '<a href="https://2gis.ru/tomsk/firm/70000001043751588/tab/photos" target="_blank" style="color:inherit;border-bottom:1px solid rgba(201,162,126,.6);padding-bottom:3px">Смотреть студию →</a>',
           {1200: 12}, color=TAN, weight=500, ls=2, upper=True, wmode='fixed', width=220)
    return b


def contacts():
    # 2026-12-16: back to light (whyus removed, price light -> original order alternates again)
    b = Builder(bg=BEIGE, pad=(90, 20, 60, 20), pad_m=(60, 20, 40, 20), gap=34)
    head(b, 'Контакты', 'Ждём вас в студии')
    b.text(None, '<a href="tel:+79539212323" style="color:inherit">+7 (953) 921-23-23</a>', {1200: 44, 960: 40, 640: 34, 360: 28},
           color=BROWN, weight=300, lh=1.1, align='center', anim=('zoomin', 0.1))
    b.text(None, 'г. Томск, ул. Вершинина, 17А<br>Ежедневно с 10:00 до 21:00', {1200: 18, 360: 16}, color=INK, weight=400, lh=1.6,
           align='center', anim=('fadeinup', 0.2))
    b.text(None, '<a href="https://t.me/Massagemasterskaya_bot" style="color:inherit">Telegram</a>   ·   <a href="https://vk.com/mmassage_tomsk" style="color:inherit">ВКонтакте</a>   ·   <a href="https://max.ru/id7024044722_bot" style="color:inherit">Max</a>',
           {1200: 13}, color=MUT, weight=500, ls=3, upper=True, align='center', anim=('fadein', 0.3))
    bt = b.group(None, direction={1200: 'row', 480: 'column'}, gap=16, wmode='fixed', justify='center', align='center',
                 width={1200: 560, 960: 560, 640: 560, 480: 440, 360: 320}, name='btns')
    b.button(bt, 'Записаться онлайн', DIKIDI, width=250, filled=True, dark=True)
    b.button(bt, 'Позвонить', 'tel:+79539212323', width=250, dark=True)
    return b


def footer():
    b = Builder(bg=DARK, pad=(50, 20, 50, 20), pad_m=(40, 20, 40, 20), gap=16)
    b.text(None, 'Имеются противопоказания, необходима консультация специалиста', {1200: 13, 360: 11}, color=TAN, weight=500, ls=3,
           upper=True, align='center')
    b.text(None, 'ООО «Эпицентр» · ОГРН 1197031055044 · ИНН 7024044722<br><a href="https://static.tildacdn.com/tild6363-3131-4035-a137-643530636239/0053_1.png" style="color:inherit">Лицензия № Л041-01043-70/00361045 от 29.03.2021</a> · <a href="/policy" style="color:inherit">Политика конфиденциальности</a> · <a href="/page37284441.html" style="color:inherit">Вакансии</a>',
           {1200: 13}, color=MUT_D, weight=400, lh=1.7, align='center')
    return b


ALL = ['about', 'problems', 'price_head', 'whyus', 'team', 'reviews_head', 'spa', 'cert_head', 'gallery', 'contacts', 'footer']


# Anna 2026-12-17: «Наша студия» collage as Zero (was T123 6930578201) so photos can be swapped in the Zero editor.
# Order = old MM_STUDIO: 1 wide, 2-3 tall | 4,6 tall, 5 wide (phone: wide, pair, pair, wide).
STUDIO6 = ['https://static.tildacdn.com/' + u for u in [
    'tila3164-3462-4431-b363-633835616339/mm-room-wide.jpg', 'tila3862-6130-4533-a338-663338353539/mm-hair-wash.jpg',
    'tila3831-3062-4966-a666-353536326632/mm-room-tall.jpg', 'tila3362-3730-4264-b432-326564376336/mm-shelf-diffusers.jpg',
    'tild6437-3366-4135-b239-623563373435/0005.jpg', 'tild6634-3730-4365-a232-623664363836/646625.jpg']]


def studio():
    b = Builder(bg=DARK, pad=(90, 20, 90, 20), pad_m=(64, 16, 70, 16), gap=40, gap_m=26)
    top = b.group(None, gap=16, wmode='fixed', width=CW, name='Head')
    ov(b, top, 'Наша студия', align='left')
    b.els[-1]['color'] = TAN
    b.text(top, 'Пространство, где каждая деталь располагает к отдыху', {1200: 40, 640: 32, 360: 28}, color=CREAM_T,
           weight=400, lh=1.12, wmode='fixed', width={1200: 640, 960: 640, 640: 600, 480: 440, 360: 320}, anim=('fadeinup', 0.1, 1.2))
    G = {1200: 14, 960: 14, 640: 8, 480: 8, 360: 8}
    col = {r: (CW[r] - 3 * G[r]) // 4 for r in (1200, 960)}
    WIDE_W = {1200: 2 * col[1200] + 14, 960: 2 * col[960] + 14, 640: 600, 480: 440, 360: 320}
    WIDE_H = {1200: 367, 960: 300, 640: 400, 480: 293, 360: 213}
    TALL_W = {1200: col[1200], 960: col[960], 640: 296, 480: 216, 360: 156}
    TALL_H = {1200: 367, 960: 300, 640: 395, 480: 288, 360: 208}
    grid = b.group(None, gap=G, wmode='fixed', width=CW, name='Фото (меняйте картинки здесь)')
    def wide(parent, i):
        b.image(parent, STUDIO6[i], WIDE_W, WIDE_H, wmode='fixed', radius=6, anim=('fadeinup', 0.05 * i, 1.2), name=f'Фото {i + 1}')
    def pair(parent, i, j):
        pr = b.group(parent, direction='row', gap=G, name='pair')
        for k in (i, j):
            b.image(pr, STUDIO6[k], TALL_W, TALL_H, wmode='fixed', radius=6, anim=('fadeinup', 0.05 * k, 1.2), name=f'Фото {k + 1}')
    r1 = b.group(grid, direction={1200: 'row', 640: 'column'}, gap=G, name='row 1')
    wide(r1, 0); pair(r1, 1, 2)
    r2 = b.group(grid, direction={1200: 'row', 640: 'column'}, gap=G, name='row 2')
    pair(r2, 3, 5); wide(r2, 4)
    return b

if __name__ == '__main__':
    for name in sys.argv[1:] or ALL:
        b = globals()[name]()
        open(f'{OUT}/v6_{name}.json', 'w').write(b.json())
        print(name, len(b.els), 'els', len(b.groups), 'groups')
