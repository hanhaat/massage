"""Variant 4 (Pinterest board): quiet-luxury spa hotel. Light sand sections alternating with chocolate bands,
serif display headings (Cormorant), small spaced sans labels, arch-top photos, collages, big wordmark footer."""
import sys, os
from zb import *
import sections as s1
import sections_v3 as s3

DIKIDI, CDN = s1.DIKIDI, s1.CDN
OUT = os.path.dirname(os.path.abspath(__file__)) + '/json'
SAND, SAND2, PAPER = '#ebe4d8', '#e2d9cb', '#f5f0e8'
INK, INK_M = '#2b1e19', '#7b6b5f'
CHOC = '#2a1a15'
OLIVE = '#7d7656'
SERIF = FONT  # vlad 2026-12-12: Gilroy everywhere
ARCH = '999px 999px 4px 4px'


def label(b, p, t, color=INK_M, align='center', anim='fadein'):
    return b.text(p, t, {1200: 12}, color=color, weight=500, ls=4, upper=True, align=align, anim=anim)


def serif(b, p, t, size, color=INK, align='center', anim=('fadeinup', 0.1, 1.2), lh=1.12, italic=False, width=None, wmode='fill'):
    t = t.replace('<em>', '<span style="opacity:.55">').replace('</em>', '</span>')
    if italic:
        t = '<span style="opacity:.8">' + t + '</span>'
    return b.text(p, t, size, color=color, weight=300, lh=lh, align=align, anim=anim, font=SERIF,
                  width=width, wmode=wmode)


H1 = {1200: 64, 960: 54, 640: 44, 360: 34}
H2 = {1200: 50, 960: 44, 640: 38, 360: 30}
CW = {1200: 900, 960: 800, 640: 600, 480: 440, 360: 320}


def head(b, over, title, color=INK, lab=INK_M, size=H2):
    h = b.group(None, gap=22, wmode='fixed', align='center', width=CW, name='Head')
    label(b, h, over, lab)
    serif(b, h, title, size, color)
    return h


def about():
    b = Builder(bg=SAND, pad=(140, 20, 140, 20), gap=80)
    h = b.group(None, gap=28, wmode='fixed', align='center', width={1200: 1000, 960: 860, 640: 600, 480: 440, 360: 320}, name='Head')
    label(b, h, 'Массажная мастерская · Томск')
    serif(b, h, 'Студия массажа и СПА в самом сердце Томска, где <em>продумана каждая деталь</em>',
          {1200: 46, 960: 40, 640: 34, 360: 27}, lh=1.2)
    # collage: small / tall arch / small
    r = b.group(None, direction='row', gap={1200: 28, 960: 22, 640: 14, 360: 10}, align='flex-end', justify='center',
                wmode='fixed', name='Collage')
    sw = {1200: 260, 960: 210, 640: 150, 480: 110, 360: 88}
    b.image(r, CDN + s1.GAL[1], sw, {1200: 330, 960: 270, 640: 190, 480: 140, 360: 112}, wmode='fixed', radius=4, anim=('fadeinleft', 0.3, 1.2))
    b.prx(b.els[-1]['elem_id'], 110)
    b.image(r, CDN + s1.GAL[0], {1200: 400, 960: 330, 640: 240, 480: 180, 360: 120},
            {1200: 540, 960: 450, 640: 320, 480: 240, 360: 170}, wmode='fixed', br=ARCH, anim=('zoomin', 0, 1.4))
    b.image(r, CDN + s1.GAL[3], sw, {1200: 330, 960: 270, 640: 190, 480: 140, 360: 112}, wmode='fixed', radius=4, anim=('fadeinright', 0.3, 1.2))
    b.prx(b.els[-1]['elem_id'], 110)
    row = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 0, 640: 36}, wmode='fixed', name='Numbers')
    nums = [('10–21', 'ежедневно, без выходных'), ('8', 'мастеров с медицинским<br>и спортивным образованием'),
            ('22', 'года — максимальный<br>стаж в команде'), ('17А', 'ул. Вершинина, центр Томска')]
    for i, (n, d) in enumerate(nums):
        c = b.group(row, gap=8, align='center', name=n)
        b.text(c, n, {1200: 54, 960: 46, 360: 42}, color=OLIVE, weight=300, lh=1, align='center', anim=('zoomin', 0.15 * i, 1.2))
        b.text(c, d, {1200: 13}, color=INK_M, weight=400, lh=1.5, align='center', anim=('fadeinup', 0.15 * i + 0.2))
    return b


def band():
    """Chocolate band with the slogan line (static 'marquee' strip)."""
    b = Builder(bg=CHOC, pad=(34, 0, 34, 0), pad_m=(24, 0, 24, 0), gap=0)
    serif(b, None, 'Массаж  ✦  СПА-ритуалы  ✦  Подарочные сертификаты  ✦  Центр Томска',
          {1200: 26, 960: 22, 640: 17, 360: 13}, color=CREAM, italic=True, anim=('fadeinleft', 0, 1.4), lh=1.3)
    return b


def services():
    b = Builder(bg=PAPER, pad=(130, 20, 130, 20), gap=70)
    head(b, 'Что мы предлагаем', 'Массаж <em>и</em> СПА')
    TW = {1200: 266, 960: 205, 640: 290, 480: 210, 360: 150}
    IH = {1200: 350, 960: 270, 640: 370, 480: 270, 360: 200}
    rows = b.group(None, gap=56, wmode='fixed', name='Tiles')
    for i, (t, d) in enumerate(s1.SERVICES):
        if i % 4 == 0:
            r4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 32, 960: 25, 640: 40}, name='row')
        if i % 2 == 0:
            pair = b.group(r4, direction='row', gap={1200: 32, 960: 25, 640: 20}, align='flex-start', name='pair')
        c = b.group(pair, gap=14, width=TW, wmode='fixed', align='center', name=t)
        b.image(c, CDN + s3.SERV_IMG[i], TW, IH, wmode='fill', br=ARCH, anim=('zoomin', 0.12 * (i % 4), 1.2))
        serif(b, c, t, {1200: 22, 360: 18}, lh=1.2, anim=('fadeinup', 0.12 * (i % 4) + 0.1))
        b.text(c, d, {1200: 13}, color=INK_M, weight=400, lh=1.5, align='center', anim=('fadein', 0.12 * (i % 4) + 0.3))
    b.button(None, 'Записаться онлайн', DIKIDI, width=260, filled=True, dark=True, anim='fadeinup')
    return b


def prices():
    b = Builder(bg=CHOC, pad=(130, 20, 130, 20), gap=70)
    head(b, 'Стоимость', 'Меню <em>студии</em>', color=CREAM, lab='#b9ad9c')
    W8 = {1200: 800, 960: 780, 640: 600, 480: 440, 360: 320}
    col = b.group(None, gap=64, width=W8, wmode='fixed', name='Menu')
    for title, rows in s1.PRICES:
        sec = b.group(col, gap=0, name=title)
        serif(b, sec, title, {1200: 28, 360: 24}, color=CREAM, italic=True, anim=('fadeinup', 0, 1.2))
        sp = b.group(sec, gap=0, padding='20 0 0 0', name='rows')
        for k, (n, d, p) in enumerate(rows):
            r = b.group(sp, direction='row', gap=20, padding='14 0 14 0', justify='space-between', align='flex-end', name='row')
            nt = b.group(r, gap=3, name='name')
            b.text(nt, n, {1200: 18, 360: 16}, weight=400, lh=1.35, anim=('fadeinleft', 0.05 * k))
            if d:
                b.text(nt, d, {1200: 13}, color=MUTED, weight=400, lh=1.4)
            b.text(r, p, {1200: 18, 360: 16}, color=CREAM, weight=400, lh=1.35, align='right', anim=('fadeinright', 0.05 * k),
                   width={1200: 220, 360: 120}, wmode='fixed')
            b.line(sp, opacity=0.12)
    b.button(None, 'Записаться онлайн', DIKIDI, width=260, filled=True, anim='fadeinup')
    return b


def spa():
    b = Builder(bg=SAND, pad=(130, 20, 130, 20), gap=70)
    head(b, 'СПА-программы', 'Ритуалы <em>для тела и мыслей</em>')
    CW3 = {1200: 365, 960: 283, 640: 600, 480: 440, 360: 320}
    rows = b.group(None, gap=28, wmode='fixed', name='Cards')
    for i, (t, dur, price, items) in enumerate(s1.SPA):
        if i % 3 == 0:
            r = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 32, 960: 25, 640: 24}, align='stretch', name='row')
        c = b.group(r, gap=14, width=CW3, wmode='fixed', bg=PAPER, radius=22, padding='14 14 28 14', name=t)
        b.image(c, CDN + s1.SPA_IMG[i % len(s1.SPA_IMG)], {1200: 337, 960: 255, 640: 572, 480: 412, 360: 292},
                {1200: 230, 960: 190, 640: 300, 480: 240, 360: 190}, wmode='fill', radius=14, anim=('zoomin', 0.12 * (i % 3), 1.2))
        g = b.group(c, gap=12, padding='6 10 0 10', name='text')
        # fixed body height on desktop/tablet so every «Записаться» sits on one line
        gd = b.groups[-1]
        gd.update({'heightmode': 'fixed', 'height': '206', 'height-res-960': '270',
                   'heightmode-res-640': 'hug', 'overflow': 'visible visible'})
        label(b, g, f'{dur}  ·  {price}', color=OLIVE, align='left', anim=('fadein', 0.12 * (i % 3) + 0.2))
        serif(b, g, t, {1200: 24, 960: 22, 360: 22}, align='left', lh=1.2, anim=('fadeinup', 0.12 * (i % 3) + 0.2))
        b.text(g, items, {1200: 14}, color=INK_M, weight=400, lh=1.6, anim=('fadein', 0.12 * (i % 3) + 0.35))
        bw = b.group(c, padding='0 10 0 10', name='btn')
        b.button(bw, 'Записаться', DIKIDI, width=170, height=46, filled=True, dark=True, anim=('fadeinup', 0.12 * (i % 3) + 0.4))
    return b


def cert_head():
    b = Builder(bg=CHOC, pad=(120, 20, 60, 20), gap=40)
    r = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 90, 960: 60, 640: 40}, align='center',
                wmode='fixed', name='Cert')
    b.image(r, CDN + s1.GAL[2], {1200: 420, 960: 360, 640: 320, 360: 260}, {1200: 520, 960: 450, 640: 400, 360: 320},
            wmode='fixed', br=ARCH, anim=('fadeinleft', 0, 1.3))
    t = b.group(r, gap=22, name='text', width={1200: 560, 960: 440, 640: 600, 480: 440, 360: 320}, wmode='fixed')
    label(b, t, 'Подарочные сертификаты', color='#b9ad9c', align='left')
    serif(b, t, 'Подарите <em>время для себя</em>', H2, color=CREAM, align='left')
    b.text(t, 'Электронный сертификат придёт на телефон сразу после оплаты. Сертификат в конверте можно забрать в студии или заказать доставку по городу.',
           {1200: 17, 360: 15}, color=SOFT, weight=400, lh=1.65, anim=('fadeinright', 0.3))
    b.button(t, 'Выбрать сертификат', '#certorder', width=250, filled=True, anim=('fadeinup', 0.3))
    return b


def team():
    b = Builder(bg=PAPER, pad=(130, 20, 130, 20), gap=80)
    head(b, 'Команда', 'Мастера <em>студии</em>')
    a = b.group(None, direction={1200: 'row', 640: 'column'}, gap={1200: 70, 640: 30}, align='center', wmode='fixed',
                width={1200: 980, 960: 880, 640: 600, 480: 440, 360: 320}, name='Anna')
    b.image(a, CDN + s1.TEAM_IMG[0], {1200: 300, 360: 240}, {1200: 400, 360: 320}, wmode='fixed', br=ARCH, anim=('fadeinleft', 0, 1.3))
    q = b.group(a, gap=20, name='quote')
    serif(b, q, '«Для меня „Массажная мастерская“ — не просто работа, это моя жизнь. Я старалась продумать всё до мелочей, чтобы вам было максимально комфортно.»',
          {1200: 26, 960: 24, 360: 20}, align='left', italic=True, lh=1.45, anim=('fadeinright', 0.2, 1.2))
    label(b, q, 'Анна, основатель студии', align='left', color=OLIVE)
    TW = {1200: 245, 960: 200, 640: 280, 480: 210, 360: 150}
    rows = b.group(None, gap=56, wmode='fixed', name='Masters')
    for i, (n, role, bio) in enumerate(s1.TEAM):
        if i % 4 == 0:
            r4 = b.group(rows, direction={1200: 'row', 640: 'column'}, gap={1200: 60, 960: 33, 640: 40}, justify='center', name='row')
        if i % 2 == 0:
            pair = b.group(r4, direction='row', gap={1200: 60, 960: 33, 640: 40, 480: 20, 360: 20}, justify='center', align='flex-start', name='pair')
        c = b.group(pair, gap=10, width=TW, wmode='fixed', align='center', name=n)
        b.image(c, CDN + s1.TEAM_IMG[i + 1], TW, {1200: 310, 960: 250, 640: 350, 480: 260, 360: 190}, wmode='fixed',
                br=ARCH, anim=('zoomin', 0.12 * (i % 4), 1.2))
        serif(b, c, n, {1200: 21, 360: 18}, lh=1.2, anim=('fadeinup', 0.12 * (i % 4) + 0.15))
        b.text(c, role, {1200: 13}, color=INK_M, weight=400, lh=1.5, align='center', anim=('fadein', 0.12 * (i % 4) + 0.3))
    return b


def reviews_head():
    b = Builder(bg=CHOC, pad=(120, 20, 40, 20), gap=30)
    head(b, 'Отзывы', 'Нам <em>доверяют</em>', color=CREAM, lab='#b9ad9c')
    b.button(None, 'Читать отзывы', '#popup:embedcode', width=240, anim=('fadeinup', 0.2))
    return b


def gallery():
    b = Builder(bg=SAND, pad=(60, 20, 130, 20), pad_m=(40, 20, 80, 20), gap=50)
    head(b, 'Наша студия', '<em>Атмосфера</em>')
    WW = {1200: 1160, 960: 900, 640: 600, 480: 440, 360: 320}
    g = b.group(None, direction={1200: 'row', 640: 'column'}, gap=14, width=WW, wmode='fixed', name='Collage')
    b.image(g, CDN + s1.GAL[4], {1200: 560, 960: 440, 640: 600, 480: 440, 360: 320},
            {1200: 600, 960: 480, 640: 420, 480: 330, 360: 260}, wmode='fixed', br='300px 300px 4px 4px', anim=('fadeinleft', 0, 1.3))
    right = b.group(g, gap=14, name='right')
    for k in range(2):
        pr = b.group(right, direction='row', gap=14, name='pair')
        for q in range(2):
            idx = [5, 6, 7, 1][k * 2 + q]
            b.image(pr, CDN + s1.GAL[idx], {1200: 286, 960: 223, 640: 293, 480: 213, 360: 153},
                    {1200: 293, 960: 233, 640: 260, 480: 200, 360: 150}, wmode='fill', radius=4, anim=('zoomin', 0.15 * (k * 2 + q) + 0.2, 1.2))
    return b


def contacts():
    b = Builder(bg=CHOC, pad=(130, 20, 100, 20), gap=36)
    head(b, 'Контакты', 'Ждём <em>вас</em>', color=CREAM, lab='#b9ad9c')
    serif(b, None, '<a href="tel:+79539212323" style="color:inherit">+7 (953) 921-23-23</a>', {1200: 48, 960: 44, 640: 38, 360: 30},
          color=CREAM, anim=('zoomin', 0.1, 1.2))
    b.text(None, 'г. Томск, ул. Вершинина, 17А<br>Ежедневно с 10:00 до 21:00', {1200: 18, 360: 16}, weight=400, lh=1.6,
           color=SOFT, align='center', anim=('fadeinup', 0.2))
    b.text(None, '<a href="https://t.me/Massagemasterskaya_bot" style="color:inherit">Telegram</a>   ·   <a href="https://vk.com/mmassage_tomsk" style="color:inherit">ВКонтакте</a>   ·   <a href="https://max.ru/id7024044722_bot" style="color:inherit">Max</a>',
           {1200: 13}, color='#b9ad9c', weight=500, ls=3, upper=True, align='center', anim=('fadein', 0.3))
    bt = b.group(None, direction={1200: 'row', 480: 'column'}, gap=16, wmode='fixed', justify='center', align='center',
                 width={1200: 560, 960: 560, 640: 560, 480: 440, 360: 320}, name='btns')
    b.button(bt, 'Записаться онлайн', DIKIDI, width=250, filled=True)
    b.button(bt, 'Позвонить', 'tel:+79539212323', width=250)
    return b


def footer():
    b = Builder(bg=CHOC, pad=(40, 20, 50, 20), gap=26)
    b.line(None, opacity=0.15)
    serif(b, None, 'МАССАЖНАЯ<br>МАСТЕРСКАЯ', {1200: 104, 960: 84, 640: 58, 480: 44, 360: 34}, color=CREAM, lh=1.0,
          anim=('fadeinup', 0, 1.5))
    b.text(None, 'Имеются противопоказания, необходима консультация специалиста', {1200: 12}, color='#b9ad9c', weight=500, ls=3,
           upper=True, align='center')
    b.text(None, 'ООО «Эпицентр» · ОГРН 1197031055044 · ИНН 7024044722<br><a href="https://static.tildacdn.com/tild6363-3131-4035-a137-643530636239/0053_1.png" style="color:inherit">Лицензия № Л041-01043-70/00361045 от 29.03.2021</a> · <a href="/policy" style="color:inherit">Политика конфиденциальности</a> · <a href="/page37284441.html" style="color:inherit">Вакансии</a>',
           {1200: 13}, color=MUTED, weight=400, lh=1.7, align='center')
    return b


ALL = ['about', 'band', 'services', 'prices', 'spa', 'cert_head', 'team', 'reviews_head', 'gallery', 'contacts', 'footer']

if __name__ == '__main__':
    for name in sys.argv[1:] or ALL:
        b = globals()[name]()
        open(f'{OUT}/v4_{name}.json', 'w').write(b.json())
        print(name, len(b.els), 'els', len(b.groups), 'groups')
