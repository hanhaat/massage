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
BEIGE, BEIGE2, CARDL = '#efebe4', '#e5dfd5', '#f9f7f3'
INK, BROWN, MUT = '#241913', '#6e3b28', '#5c5047'
# 2026-12-13 Anna: alternate dark / light sections (softer jump from the dark hero)
DARK, CREAM_T, TAN, MUT_D = '#2a1e18', '#efe6da', '#c9a27e', '#bfb2a4'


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


def about():
    # Anna: lighter background, no quotation marks, less empty space above the block
    b = Builder(bg=DARK, pad=(120, 20, 90, 20), pad_m=(100, 20, 60, 20), gap=60)
    head(b, 'Массажная мастерская · Томск', 'Студия массажа и СПА в самом сердце Томска, где продумана каждая деталь',
         size={1200: 40, 960: 36, 640: 30, 360: 24}, dark=True)
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 0, 640: 36}, wmode='fixed', name='Numbers')
    nums = [('10–21', 'ежедневно,<br>без выходных'), ('8', 'мастеров с медицинским<br>и спортивным образованием'),
            ('22', 'года — максимальный<br>стаж в команде'), ('17А', 'ул. Вершинина,<br>центр Томска')]
    for i, (n, d) in enumerate(nums):
        c = b.group(row, gap=10, align='center', name=n)
        b.text(c, n, {1200: 64, 960: 54, 640: 52, 360: 46}, color=TAN, weight=300, lh=1, align='center', anim=('zoomin', 0.12 * i, 1.1))
        b.text(c, d, {1200: 14}, color=MUT_D, weight=400, lh=1.5, align='center', anim=('fadeinup', 0.12 * i + 0.15))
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


def problems():
    b = Builder(bg=BEIGE, pad=(90, 20, 90, 20), pad_m=(60, 20, 60, 20), gap=50)
    head(b, 'С чем к нам приходят', 'Какую задачу решим',
         'Не обязательно разбираться в видах массажа. Выберите, что беспокоит, а администратор поможет с процедурой и длительностью.')
    TW = {1200: 272, 960: 211, 640: 290, 480: 210, 360: 150}
    rows = b.group(None, gap={1200: 24, 640: 20}, wmode='fixed', name='Cards')
    for i, (t, d, fit, img, link) in enumerate(PROBLEMS):
        if i % 4 == 0:
            r4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 24, 960: 18, 640: 20}, name='row')
        if i % 2 == 0:
            pair = b.group(r4, direction='row', gap={1200: 24, 960: 18, 640: 20}, align='flex-start', name='pair')
        c = b.group(pair, gap=0, width=TW, wmode='fixed', bg=CARDL, radius=16, name=t)
        src = CDN + (s3.SERV_IMG[img[1]] if img[0] == 's' else s1.GAL[img[1]])
        b.image(c, src, TW, {1200: 180, 960: 150, 640: 190, 480: 150, 360: 120}, wmode='fill',
                br='16px 16px 0px 0px', anim=('fadein', 0.1 * (i % 4), 1.2))
        body = b.group(c, gap=10, padding='20 20 22 20', name='body')
        top = b.group(body, gap=10, name='top')
        # fixed text height on desktop/tablet so the links line up in a row
        b.groups[-1].update({'heightmode': 'fixed', 'height': '178', 'height-res-960': '210',
                             'heightmode-res-640': 'hug', 'height-res-640': '10'})
        b.text(top, t, {1200: 21, 960: 19, 360: 17}, color=INK, weight=400, lh=1.2, anim=('fadeinup', 0.1 * (i % 4) + 0.1))
        b.text(top, d, {1200: 14, 360: 13}, color=MUT, weight=400, lh=1.5, anim=('fadein', 0.1 * (i % 4) + 0.2))
        b.text(top, 'Подойдёт', {1200: 11}, color=BROWN, weight=500, ls=3, upper=True)
        b.text(top, fit, {1200: 14, 360: 13}, color=INK, weight=400, lh=1.45)
        cap = 'Подарить сертификат →' if link == '#cert' else 'Записаться →'
        b.text(body, f'<a href="{link}"{" target=\"_blank\"" if link.startswith("http") else ""} style="color:inherit;border-bottom:1px solid rgba(123,67,48,.45);padding-bottom:3px">{cap}</a>',
               {1200: 12}, color=BROWN, weight=500, ls=2, upper=True, anim=('fadein', 0.1 * (i % 4) + 0.3))
    bt = b.group(None, direction={1200: 'row', 480: 'column'}, gap=16, wmode='fixed', justify='center', align='center',
                 width={1200: 560, 960: 560, 640: 560, 480: 440, 360: 320}, name='btns')
    b.button(bt, 'Помочь выбрать массаж', '#popup:myform1', width=260, filled=True, dark=True, anim='fadeinup')
    b.button(bt, 'Записаться онлайн', DIKIDI, width=260, dark=True, anim=('fadeinup', 0.1))
    return b


def price_head():
    b = Builder(bg=DARK, pad=(80, 20, 0, 20), pad_m=(60, 20, 0, 20), gap=20)
    head(b, 'Стоимость', 'Прайс', dark=True)
    return b


ALL = ['about', 'problems', 'price_head']

if __name__ == '__main__':
    for name in sys.argv[1:] or ALL:
        b = globals()[name]()
        open(f'{OUT}/v6_{name}.json', 'w').write(b.json())
        print(name, len(b.els), 'els', len(b.groups), 'groups')
