"""Variant 5: editorial / magazine. Left-aligned, numbered sections ('01 — Студия'), split screens
(sticky-like heading column + content column), oxblood & espresso palette, blush accent, sharp rectangular photos,
index-style service list. Font: Gilroy only."""
import sys, os
from zb import *
import sections as s1
import sections_v3 as s3

DIKIDI, CDN = s1.DIKIDI, s1.CDN
OUT = os.path.dirname(os.path.abspath(__file__)) + '/json'
ESP = '#120a09'      # espresso
OXB = '#3b1613'      # oxblood (tile colour from the hero)
BLUSH = '#d9a88f'    # accent
LEFT = {1200: 330, 960: 260, 640: 600, 480: 440, 360: 320}
SPLIT_GAP = {1200: 70, 960: 50, 640: 36}


def num(b, p, n, title, anim=('fadeinleft', 0)):
    return b.text(p, f'{n} — {title}', {1200: 13}, color=BLUSH, weight=500, ls=4, upper=True, anim=anim)


def h(b, p, t, size=None, anim=('fadeinleft', 0.1, 1.2), color=CREAM, align='left'):
    return b.text(p, t, size or {1200: 46, 960: 38, 640: 34, 360: 28}, color=color, weight=300, lh=1.12, align=align, anim=anim)


def split(b, n, title, heading, lead=None, bg_gap=None):
    """Row: left heading column + right content column. Returns right column id."""
    r = b.group(None, direction={1200: 'row', 640: 'column'}, gap=SPLIT_GAP, wmode='fixed', align='flex-start', name='Split')
    l = b.group(r, gap=22, width=LEFT, wmode='fixed', name='Left')
    num(b, l, n, title)
    h(b, l, heading)
    if lead:
        b.text(l, lead, {1200: 15}, color=MUTED, weight=400, lh=1.65, anim=('fadeinleft', 0.2))
    right = b.group(r, gap=0, name='Right')
    return l, right


def about():
    b = Builder(bg=ESP, pad=(150, 20, 150, 20), gap=90)
    t = b.group(None, gap=30, wmode='fixed', name='Intro')
    num(b, t, '01', 'Студия')
    b.text(t, 'Студия массажа и СПА<br>в самом сердце Томска,<br><span style="color:#d9a88f">где продумана каждая деталь</span>',
           {1200: 72, 960: 60, 640: 44, 480: 36, 360: 30}, weight=300, lh=1.05, anim=('fadeinup', 0.1, 1.4))
    r = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 30, 640: 24}, wmode='fixed', align='flex-end', name='Photos')
    b.image(r, CDN + s1.GAL[0], {1200: 700, 960: 540, 640: 600, 480: 440, 360: 320},
            {1200: 470, 960: 380, 640: 400, 480: 300, 360: 220}, wmode='fixed', anim=('fadeinleft', 0, 1.3))
    c = b.group(r, gap=26, name='side')
    b.image(c, CDN + s1.GAL[3], {1200: 430, 960: 330, 640: 600, 480: 440, 360: 320},
            {1200: 300, 960: 240, 640: 300, 480: 240, 360: 190}, wmode='fill', anim=('fadeinright', 0.2, 1.3))
    b.text(c, '8 мастеров с медицинским и спортивным образованием.<br>Ежедневно с 10:00 до 21:00, ул. Вершинина, 17А.',
           {1200: 16, 360: 15}, color=SOFT, weight=400, lh=1.65, anim=('fadeinup', 0.35))
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 0, 640: 0}, wmode='fixed', name='Facts')
    facts = [('10–21', 'ежедневно'), ('8', 'мастеров'), ('22', 'года — максимальный стаж'), ('17А', 'ул. Вершинина')]
    for i, (n, d) in enumerate(facts):
        c = b.group(row, gap=8, padding='26 0 26 0', name=n)
        b.line(c, opacity=0.18)
        b.text(c, n, {1200: 44, 360: 38}, color=CREAM, weight=300, lh=1.1, anim=('fadeinup', 0.12 * i, 1.1))
        b.text(c, d, {1200: 12}, color=MUTED, weight=500, ls=3, upper=True, anim=('fadein', 0.12 * i + 0.2))
    return b


def services():
    b = Builder(bg=OXB, pad=(130, 20, 130, 20), gap=60)
    l, right = split(b, '02', 'Услуги', 'Массаж и СПА')
    b.image(l, CDN + s3.SERV_IMG[1], LEFT, {1200: 400, 960: 330, 640: 340, 480: 280, 360: 220}, wmode='fixed',
            anim=('zoomin', 0.2, 1.3))
    b.line(right, opacity=0.2)
    for i, (t, d) in enumerate(s1.SERVICES):
        r = b.group(right, direction={1200: 'row', 480: 'column'}, gap={1200: 24, 480: 6}, padding='22 0 22 0',
                    align={1200: 'center', 480: 'flex-start'}, name=t)
        b.text(r, f'{i+1:02d}', {1200: 13}, color=BLUSH, weight=500, ls=2, width={1200: 46}, wmode='fixed',
               anim=('fadein', 0.03 * i))
        b.text(r, t, {1200: 26, 960: 22, 360: 20}, weight=300, lh=1.2, width={1200: 340, 960: 260, 640: 250, 480: 400, 360: 280},
               wmode={1200: 'fixed', 480: 'fill'}, anim=('fadeinup', 0.03 * i))
        b.text(r, d, {1200: 14}, color=SOFT, weight=400, lh=1.5, anim=('fadeinup', 0.03 * i + 0.1))
        b.line(right, opacity=0.2)
    bt = b.group(right, padding='40 0 0 0', name='btn')
    b.button(bt, 'Записаться онлайн', DIKIDI, width=260, filled=True, anim='fadeinup')
    return b


def prices():
    b = Builder(bg=ESP, pad=(130, 20, 130, 20), gap=60)
    l, right = split(b, '03', 'Стоимость', 'Цены')
    b.button(l, 'Записаться онлайн', DIKIDI, width=240, filled=True, anim=('fadeinup', 0.3))
    right_g = [g for g in b.groups if g['id'] == right][0]
    right_g.update(per_res('flexgapy', {1200: 56}))
    for k, (title, rows) in enumerate(s1.PRICES):
        sec = b.group(right, gap=0, name=title)
        b.text(sec, title, {1200: 13}, color=BLUSH, weight=500, ls=4, upper=True, anim='fadein')
        sp = b.group(sec, gap=0, padding='14 0 0 0', name='rows')
        for j, (n, d, p) in enumerate(rows):
            r = b.group(sp, direction='row', gap=20, padding='16 0 16 0', justify='space-between', align='flex-end', name='row')
            nt = b.group(r, gap=4, name='name')
            b.text(nt, n, {1200: 20, 360: 16}, weight=300, lh=1.3, anim=('fadeinup', 0.04 * j))
            if d:
                b.text(nt, d, {1200: 13}, color=MUTED, weight=400, lh=1.4)
            b.text(r, p, {1200: 20, 360: 16}, color=BLUSH, weight=300, lh=1.3, align='right',
                   width={1200: 220, 360: 120}, wmode='fixed', anim=('fadeinup', 0.04 * j))
            b.line(sp, opacity=0.14)
    return b


def spa():
    b = Builder(bg=OXB, pad=(130, 20, 130, 20), gap=60)
    t = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 40, 640: 22}, justify='space-between',
                align={1200: 'flex-end', 640: 'flex-start'}, wmode='fixed', name='Head')
    l = b.group(t, gap=22, name='l')
    num(b, l, '04', 'СПА')
    h(b, l, 'Ритуалы для тела и мыслей')
    b.button(t, 'Подарить сертификат', '#cert', width=250, anim=('fadeinright', 0.2))
    rows = b.group(None, gap=1, wmode='fixed', name='List')
    HW = {1200: 565, 960: 440, 640: 600, 480: 440, 360: 320}
    for i, (name, dur, price, items) in enumerate(s1.SPA):
        if i % 2 == 0:
            pr = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 30, 960: 20, 640: 0}, align='stretch', name='pair')
        c = b.group(pr, direction='row', gap={1200: 22, 360: 16}, width=HW, wmode='fixed', padding='26 0 26 0',
                    align='flex-start', name=name)
        b.image(c, CDN + s1.SPA_IMG[i], {1200: 150, 960: 120, 640: 150, 480: 120, 360: 96},
                {1200: 190, 960: 160, 640: 190, 480: 160, 360: 128}, wmode='fixed', anim=('zoomin', 0.1 * (i % 2), 1.2))
        g = b.group(c, gap=10, justify='space-between', name='t')
        # fixed height so «Записаться →» sits on one line across a row (vlad, v4 feedback)
        b.groups[-1].update({'heightmode': 'fixed', 'height': '190', 'height-res-960': '220', 'heightmode-res-640': 'hug'})
        top = b.group(g, gap=10, name='top')
        b.text(top, f'{dur}  ·  {price}', {1200: 12}, color=BLUSH, weight=500, ls=3, upper=True, anim=('fadein', 0.1 * (i % 2)))
        b.text(top, name, {1200: 22, 360: 19}, weight=300, lh=1.2, anim=('fadeinup', 0.1 * (i % 2) + 0.1))
        b.text(top, items, {1200: 13}, color=MUTED, weight=400, lh=1.55, anim=('fadein', 0.1 * (i % 2) + 0.2))
        b.text(g, f'<a href="{DIKIDI}" target="_blank" style="color:inherit;border-bottom:1px solid rgba(239,228,214,.5);padding-bottom:3px">Записаться →</a>',
               {1200: 12}, color=CREAM, weight=500, ls=3, upper=True, anim=('fadein', 0.1 * (i % 2) + 0.3))
        if i % 2 == 1 or i == len(s1.SPA) - 1:
            b.line(rows, opacity=0.2)
    return b


def cert_head():
    b = Builder(bg=ESP, pad=(130, 20, 50, 20), gap=40)
    l, right = split(b, '05', 'Подарок', 'Подарочные сертификаты')
    b.text(right, 'Электронный сертификат придёт на телефон сразу после оплаты. Сертификат в конверте можно забрать в студии или заказать доставку по городу.',
           {1200: 24, 960: 21, 360: 18}, weight=300, lh=1.5, anim=('fadeinup', 0.2, 1.2))
    return b


def team():
    b = Builder(bg=OXB, pad=(130, 20, 130, 20), gap=70)
    l, right = split(b, '06', 'Команда', 'Мастера студии')
    b.text(right, '«Для меня „Массажная мастерская“ — не просто работа, это моя жизнь. Я старалась продумать всё до мелочей, чтобы вам было максимально комфортно.»',
           {1200: 26, 960: 22, 360: 19}, weight=300, lh=1.5, anim=('fadeinup', 0.1, 1.2))
    sig = b.group(right, direction='row', gap=16, align='center', padding='26 0 0 0', name='sig')
    b.image(sig, CDN + s1.TEAM_IMG[0], 64, 64, wmode='fixed', radius=999, anim='zoomin')
    b.text(sig, 'Анна — основатель студии', {1200: 12}, color=BLUSH, weight=500, ls=3, upper=True, anim='fadein')
    TW = {1200: 272, 960: 210, 640: 290, 480: 210, 360: 150}
    rows = b.group(None, gap=50, wmode='fixed', name='Masters')
    for i, (n, role, bio) in enumerate(s1.TEAM):
        if i % 4 == 0:
            r4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 24, 960: 20, 640: 40}, name='row')
        if i % 2 == 0:
            pair = b.group(r4, direction='row', gap={1200: 24, 960: 20, 640: 20}, align='flex-start', name='pair')
        c = b.group(pair, gap=10, width=TW, wmode='fixed', name=n)
        b.image(c, CDN + s1.TEAM_IMG[i + 1], TW, {1200: 360, 960: 280, 640: 380, 480: 280, 360: 200}, wmode='fixed',
                anim=('fadeinup', 0.1 * (i % 4), 1.2))
        b.text(c, f'{i+1:02d}', {1200: 12}, color=BLUSH, weight=500, ls=2, anim=('fadein', 0.1 * (i % 4) + 0.2))
        b.text(c, n, {1200: 22, 360: 18}, weight=300, lh=1.2, anim=('fadeinup', 0.1 * (i % 4) + 0.2))
        b.text(c, role, {1200: 13}, color=MUTED, weight=400, lh=1.5, anim=('fadein', 0.1 * (i % 4) + 0.3))
    return b


def reviews_head():
    b = Builder(bg=ESP, pad=(130, 20, 40, 20), gap=30)
    l, right = split(b, '07', 'Отзывы', 'Нам доверяют')
    b.button(right, 'Читать отзывы', '#popup:embedcode', width=240, anim=('fadeinup', 0.2))
    return b


def gallery():
    b = Builder(bg=ESP, pad=(60, 20, 130, 20), pad_m=(40, 20, 80, 20), gap=40)
    t = b.group(None, gap=22, wmode='fixed', name='Head')
    num(b, t, '08', 'Студия')
    h(b, t, 'Атмосфера')
    WW = dict(W)
    g = b.group(None, gap=16, width=WW, wmode='fixed', name='Mosaic')
    r1 = b.group(g, direction={1200: 'row', 640: 'column'}, gap=16, name='r1')
    b.image(r1, CDN + s1.GAL[4], {1200: 760, 960: 590, 640: 600, 480: 440, 360: 320},
            {1200: 460, 960: 360, 640: 360, 480: 280, 360: 210}, wmode='fixed', anim=('fadeinleft', 0, 1.3))
    b.image(r1, CDN + s1.GAL[5], {1200: 384, 960: 294, 640: 600, 480: 440, 360: 320},
            {1200: 460, 960: 360, 640: 360, 480: 280, 360: 210}, wmode='fill', anim=('fadeinright', 0.15, 1.3))
    r2 = b.group(g, direction='row', gap=16, name='r2')
    for q, idx in enumerate([6, 7, 1]):
        b.image(r2, CDN + s1.GAL[idx], {1200: 376, 960: 289, 640: 189, 480: 136, 360: 96},
                {1200: 300, 960: 240, 640: 170, 480: 130, 360: 100}, wmode='fill', anim=('zoomin', 0.12 * q + 0.2, 1.2))
    return b


def contacts():
    b = Builder(bg=OXB, pad=(130, 20, 110, 20), gap=40)
    l, right = split(b, '09', 'Контакты', 'Ждём вас')
    b.text(right, '<a href="tel:+79539212323" style="color:inherit">+7 (953) 921-23-23</a>', {1200: 54, 960: 46, 640: 38, 360: 30},
           weight=300, lh=1.1, anim=('fadeinup', 0.1, 1.2))
    b.text(right, 'г. Томск, ул. Вершинина, 17А · ежедневно с 10:00 до 21:00', {1200: 18, 360: 16}, color=SOFT, weight=400,
           lh=1.6, anim=('fadeinup', 0.2))
    rg = [g for g in b.groups if g['id'] == right][0]
    rg.update(per_res('flexgapy', {1200: 22}))
    b.text(right, '<a href="https://t.me/Massagemasterskaya_bot" style="color:inherit">Telegram</a>   ·   <a href="https://vk.com/mmassage_tomsk" style="color:inherit">ВКонтакте</a>   ·   <a href="https://max.ru/id7024044722_bot" style="color:inherit">Max</a>',
           {1200: 13}, color=BLUSH, weight=500, ls=3, upper=True, anim=('fadein', 0.3))
    bt = b.group(right, direction={1200: 'row', 480: 'column'}, gap=16, padding='14 0 0 0', name='btns')
    b.button(bt, 'Записаться онлайн', DIKIDI, width=250, filled=True, anim=('fadeinup', 0.35))
    b.button(bt, 'Позвонить', 'tel:+79539212323', width=250, anim=('fadeinup', 0.45))
    return b


def footer():
    b = Builder(bg=ESP, pad=(60, 20, 50, 20), gap=30)
    r = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 40, 640: 24}, justify='space-between',
                align={1200: 'flex-end', 640: 'flex-start'}, wmode='fixed', name='Foot')
    b.text(r, 'Массажная<br>мастерская', {1200: 40, 360: 30}, weight=300, lh=1.05, width={1200: 400, 640: 600, 480: 440, 360: 320},
           wmode='fixed', anim=('fadeinup', 0, 1.2))
    b.text(r, 'ООО «Эпицентр» · ОГРН 1197031055044 · ИНН 7024044722<br><a href="https://static.tildacdn.com/tild6363-3131-4035-a137-643530636239/0053_1.png" style="color:inherit">Лицензия № Л041-01043-70/00361045 от 29.03.2021</a><br><a href="/policy" style="color:inherit">Политика конфиденциальности</a> · <a href="/page37284441.html" style="color:inherit">Вакансии</a>',
           {1200: 13}, color=MUTED, weight=400, lh=1.8, align={1200: 'right', 640: 'left'} if False else 'left',
           width={1200: 520, 640: 600, 480: 440, 360: 320}, wmode='fixed')
    b.line(None, opacity=0.15)
    b.text(None, 'Имеются противопоказания, необходима консультация специалиста', {1200: 12}, color=BLUSH, weight=500, ls=3, upper=True)
    return b


ALL = ['about', 'services', 'prices', 'spa', 'cert_head', 'team', 'reviews_head', 'gallery', 'contacts', 'footer']

if __name__ == '__main__':
    for name in sys.argv[1:] or ALL:
        b = globals()[name]()
        open(f'{OUT}/v5_{name}.json', 'w').write(b.json())
        print(name, len(b.els), 'els', len(b.groups), 'groups')
