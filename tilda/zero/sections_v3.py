"""Variant 3: centred editorial layout, alternating night / chocolate backgrounds."""
import sys, os
from zb import *
import sections as s1

DIKIDI = s1.DIKIDI
CDN = s1.CDN
OUT = os.path.dirname(os.path.abspath(__file__)) + '/json'
CHOC = '#1d1210'
GOLD = '#c9a77c'   # warm accent for overlines / numerals

SERV_IMG = ['tild3739-6263-4232-a539-343665376362/image.png', 'tild6636-6630-4466-b532-396663346631/image.png',
            'tild3138-6263-4130-b433-313463383533/image.png', 'tild3464-3966-4765-b838-653461316465/image.png',
            'tild3735-6430-4236-b766-366138616433/image.png', 'tild3039-3464-4363-a531-323039626534/image.png',
            'tild6565-3764-4137-b937-643232663066/image.png', 'tild6162-6334-4166-a136-663062353063/0029.jpeg',
            'tild3465-3932-4130-b036-633662643137/image.png', 'tild3061-6266-4438-b664-653666393266/novoselovphoto_0031_.jpg',
            'tild3539-3834-4766-a135-383466326266/Instagram_post_-_114.png', 'tild6262-3135-4466-b937-623433653033/Instagram_post_-_114.png']


def ov(b, p, t, anim='fadein'):
    return b.text(p, t, {1200: 12}, color=GOLD, weight=500, ls=5, upper=True, align='center', anim=anim)


def big(b, p, t, size=None, anim=('fadeinup', 0.1)):
    return b.text(p, t, size or {1200: 64, 960: 52, 640: 40, 360: 32}, weight=300, lh=1.1, align='center', anim=anim)


def centre_head(b, over, title, size=None, width=None):
    h = b.group(None, gap=26, wmode='fixed', align='center',
                width=width or {1200: 900, 960: 800, 640: 600, 480: 440, 360: 320}, name='Head')
    ov(b, h, over)
    big(b, h, title, size)
    return h


def about():
    b = Builder(bg=NIGHT, pad=(150, 20, 150, 20), gap=90)
    h = centre_head(b, 'Массажная мастерская · Томск', '«Студия массажа и СПА в самом сердце Томска, где продумана каждая деталь»',
                    size={1200: 44, 960: 38, 640: 32, 360: 26}, width={1200: 980, 960: 840, 640: 600, 480: 440, 360: 320})
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 0, 640: 40}, wmode='fixed', name='Numbers')
    nums = [('10–21', 'ежедневно,<br>без выходных'), ('8', 'мастеров с медицинским<br>и спортивным образованием'),
            ('22', 'года — максимальный<br>стаж в команде'), ('17А', 'ул. Вершинина,<br>центр Томска')]
    for i, (n, d) in enumerate(nums):
        c = b.group(row, gap=10, align='center', name=n)
        b.text(c, n, {1200: 72, 960: 58, 640: 56, 360: 48}, color=GOLD, weight=300, lh=1, align='center', anim=('zoomin', 0.12 * i))
        b.text(c, d, {1200: 14}, color=MUTED, weight=400, lh=1.5, align='center', anim=('fadein', 0.12 * i + 0.1))
    return b


def services():
    b = Builder(bg=CHOC, pad=(130, 20, 130, 20), gap=70)
    centre_head(b, 'Что мы предлагаем', 'Массаж и СПА')
    TW = {1200: 272, 960: 210, 640: 290, 480: 210, 360: 150}
    IH = {1200: 272, 960: 210, 640: 290, 480: 210, 360: 150}
    rows = b.group(None, gap=50, wmode='fixed', name='Tiles')
    for i, (t, d) in enumerate(s1.SERVICES):
        if i % 4 == 0:
            r4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 24, 960: 20, 640: 40}, name='row')
        if i % 2 == 0:
            pair = b.group(r4, direction='row', gap={1200: 24, 960: 20, 640: 20, 360: 20}, align='flex-start', name='pair')
        c = b.group(pair, gap=14, width=TW, wmode='fixed', align='center', name=t)
        b.image(c, CDN + SERV_IMG[i], TW, IH, wmode='fill', radius=999, anim=('zoomin', 0.08 * (i % 4)))
        b.text(c, t, {1200: 20, 360: 17}, weight=300, lh=1.25, align='center', anim=('fadeinup', 0.08 * (i % 4)))
        b.text(c, d, {1200: 13}, color=MUTED, weight=400, lh=1.5, align='center')
    b.button(None, 'Записаться онлайн', DIKIDI, width=260, filled=True, anim='fadeinup')
    return b


def prices():
    b = Builder(bg=NIGHT, pad=(130, 20, 130, 20), gap=70)
    centre_head(b, 'Стоимость', 'Меню студии')
    W8 = {1200: 760, 960: 760, 640: 600, 480: 440, 360: 320}
    col = b.group(None, gap=70, width=W8, wmode='fixed', name='Menu')
    for k, (title, rows) in enumerate(s1.PRICES):
        sec = b.group(col, gap=0, name=title)
        b.text(sec, title, {1200: 13}, color=GOLD, weight=500, ls=5, upper=True, align='center', anim='fadein')
        sp = b.group(sec, gap=0, padding='24 0 0 0', name='rows')
        for n, d, p in rows:
            r = b.group(sp, direction='row', gap=20, padding='14 0 14 0', justify='space-between', align='flex-end', name='row')
            nt = b.group(r, gap=3, name='name')
            b.text(nt, n, {1200: 19, 360: 16}, weight=300, lh=1.35)
            if d:
                b.text(nt, d, {1200: 13}, color=MUTED, weight=400, lh=1.4)
            b.text(r, p, {1200: 19, 360: 16}, weight=400, lh=1.35, width={1200: 220, 360: 120}, wmode='fixed', align='right')
            b.line(sp, opacity=0.1)
    return b


def spa():
    b = Builder(bg=CHOC, pad=(130, 20, 130, 20), gap=90)
    centre_head(b, 'СПА-программы', 'Ритуалы для тела и мыслей')
    IW = {1200: 540, 960: 430, 640: 600, 480: 440, 360: 320}
    IH = {1200: 400, 960: 330, 640: 380, 480: 300, 360: 230}
    for i, (t, dur, price, items) in enumerate(s1.SPA):
        left = i % 2 == 0
        r = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 80, 960: 50, 640: 28}, wmode='fixed', align='center', name=t)
        def img():
            b.image(r, CDN + s1.SPA_IMG[i], IW, IH, wmode='fixed', radius=2, anim=('fadeinleft' if left else 'fadeinright', 0))
        def txt():
            g = b.group(r, gap=16, name='text')
            b.text(g, f'{i+1:02d}', {1200: 13}, color=GOLD, weight=500, ls=4, anim='fadein')
            b.text(g, t, {1200: 34, 960: 28, 360: 24}, weight=300, lh=1.15, anim=('fadeinup', 0.1))
            b.text(g, f'{dur}  ·  {price}', {1200: 15}, color=CREAM, weight=500, ls=1, anim=('fadeinup', 0.15))
            b.text(g, items, {1200: 15, 360: 14}, color=MUTED, weight=400, lh=1.65, anim=('fadeinup', 0.2))
            bt = b.group(g, direction='row', gap=12, padding='8 0 0 0', name='btns')
            b.button(bt, 'Записаться', DIKIDI, width={1200: 150, 360: 140}, height=46, filled=True)
            b.button(bt, 'Сертификат', '#cert', width={1200: 150, 360: 140}, height=46)
        # on phones image always first: keep image first in DOM, mirror on desktop via order of creation
        if left:
            img(); txt()
        else:
            img(); txt()
            r_g = [g for g in b.groups if g['id'] == r][0]
            r_g['flexdirection'] = 'row-reverse'
    return b


def cert_head():
    b = Builder(bg=NIGHT, pad=(130, 20, 40, 20), gap=30)
    centre_head(b, 'Подарочные сертификаты', 'Подарите время для себя')
    b.text(None, 'Электронный сертификат придёт на телефон сразу после оплаты. Сертификат в конверте можно забрать в студии или заказать доставку по городу.',
           {1200: 17, 360: 15}, color=MUTED, weight=400, lh=1.6, align='center', wmode='fixed',
           width={1200: 640, 960: 640, 640: 600, 480: 440, 360: 320}, anim=('fadeinup', 0.2))
    return b


def team():
    b = Builder(bg=CHOC, pad=(130, 20, 130, 20), gap=80)
    centre_head(b, 'Команда', 'Мастера студии')
    a = b.group(None, gap=22, wmode='fixed', align='center', width={1200: 760, 960: 700, 640: 600, 480: 440, 360: 320}, name='Anna')
    b.image(a, CDN + s1.TEAM_IMG[0], 200, 200, wmode='fixed', radius=999, anim='zoomin')
    b.text(a, '«Для меня „Массажная мастерская“ — не просто работа, это моя жизнь. Я старалась продумать всё до мелочей, чтобы вам было максимально комфортно.»',
           {1200: 26, 960: 24, 360: 19}, weight=300, lh=1.5, align='center', anim=('fadeinup', 0.1))
    b.text(a, 'Анна, основатель и руководитель студии', {1200: 12}, color=GOLD, weight=500, ls=4, upper=True, align='center', anim=('fadein', 0.2))
    TW = {1200: 240, 960: 200, 640: 280, 480: 210, 360: 150}
    rows = b.group(None, gap=60, wmode='fixed', name='Masters')
    for i, (n, role, bio) in enumerate(s1.TEAM):
        if i % 4 == 0:
            r4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 60, 960: 33, 640: 40}, justify='center', name='row')
        if i % 2 == 0:
            pair = b.group(r4, direction='row', gap={1200: 60, 960: 33, 640: 40, 480: 20, 360: 20}, justify='center', align='flex-start', name='pair')
        c = b.group(pair, gap=10, width=TW, wmode='fixed', align='center', name=n)
        b.image(c, CDN + s1.TEAM_IMG[i + 1], {1200: 200, 960: 170, 640: 200, 480: 170, 360: 130},
                {1200: 200, 960: 170, 640: 200, 480: 170, 360: 130}, wmode='fixed', radius=999, anim=('zoomin', 0.08 * (i % 4)))
        b.text(c, n, {1200: 22, 360: 19}, weight=300, lh=1.2, align='center', anim=('fadeinup', 0.08 * (i % 4)))
        b.text(c, role, {1200: 13}, color=MUTED, weight=400, lh=1.5, align='center')
    return b


def reviews_head():
    b = Builder(bg=NIGHT, pad=(130, 20, 40, 20), gap=30)
    centre_head(b, 'Отзывы', 'Нам доверяют')
    b.button(None, 'Читать отзывы', '#popup:embedcode', width=240, anim=('fadeinup', 0.2))
    return b


def gallery():
    b = Builder(bg=NIGHT, pad=(60, 0, 130, 0), pad_m=(40, 0, 80, 0), gap=50)
    centre_head(b, 'Наша студия', 'Атмосфера')
    # full-bleed strip: 4 images in a row on desktop, 2x2 on phones
    WW = {1200: 1200, 960: 960, 640: 640, 480: 480, 360: 360}
    strip = b.group(None, gap=6, width=WW, wmode='fixed', name='Strip')
    for k in range(2):
        r = b.group(strip, direction={1200: 'row', 640: 'column'}, gap=6, name='row')
        for p in range(2):
            pr = b.group(r, direction='row', gap=6, name='pair')
            for q in range(2):
                idx = k * 4 + p * 2 + q
                b.image(pr, CDN + s1.GAL[idx], {1200: 297, 960: 237, 640: 317, 480: 237, 360: 177},
                        {1200: 380, 960: 300, 640: 360, 480: 270, 360: 210}, wmode='fill', anim=('fadein', 0.08 * (p * 2 + q)))
    return b


def contacts():
    b = Builder(bg=CHOC, pad=(130, 20, 100, 20), gap=40)
    centre_head(b, 'Контакты', 'Ждём вас')
    b.text(None, '<a href="tel:+79539212323" style="color:inherit">+7 (953) 921-23-23</a>', {1200: 52, 960: 46, 640: 38, 360: 30},
           color=GOLD, weight=300, lh=1.1, align='center', anim=('zoomin', 0.1))
    b.text(None, 'г. Томск, ул. Вершинина, 17А<br>Ежедневно с 10:00 до 21:00', {1200: 20, 360: 17}, weight=300, lh=1.6,
           align='center', anim=('fadeinup', 0.2))
    b.text(None, '<a href="https://t.me/Massagemasterskaya_bot" style="color:inherit">Telegram</a>   ·   <a href="https://vk.com/mmassage_tomsk" style="color:inherit">ВКонтакте</a>   ·   <a href="https://max.ru/id7024044722_bot" style="color:inherit">Max</a>',
           {1200: 14}, color=MUTED, weight=500, ls=3, upper=True, align='center', anim=('fadein', 0.3))
    bt = b.group(None, direction={1200: 'row', 480: 'column'}, gap=16, wmode='fixed', justify='center', align='center',
                 width={1200: 560, 960: 560, 640: 560, 480: 440, 360: 320}, name='btns')
    b.button(bt, 'Записаться онлайн', DIKIDI, width=250, filled=True)
    b.button(bt, 'Позвонить', 'tel:+79539212323', width=250)
    return b


def footer():
    b = Builder(bg=NIGHT, pad=(60, 20, 60, 20), gap=18)
    b.text(None, 'Имеются противопоказания, необходима консультация специалиста', {1200: 14}, color=GOLD, weight=500, ls=3,
           upper=True, align='center')
    b.text(None, 'ООО «Эпицентр» · ОГРН 1197031055044 · ИНН 7024044722<br><a href="https://static.tildacdn.com/tild6363-3131-4035-a137-643530636239/0053_1.png" style="color:inherit">Лицензия № Л041-01043-70/00361045 от 29.03.2021</a> · <a href="/policy" style="color:inherit">Политика конфиденциальности</a> · <a href="/page37284441.html" style="color:inherit">Вакансии</a>',
           {1200: 13}, color=MUTED, weight=400, lh=1.7, align='center')
    return b


if __name__ == '__main__':
    for name in sys.argv[1:]:
        b = globals()[name]()
        open(f'{OUT}/v3_{name}.json', 'w').write(b.json())
        print(name, len(b.els), 'els', len(b.groups), 'groups')
