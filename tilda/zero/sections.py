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
    b.image(row, CDN + 'tild3831-6266-4837-a663-633433613762/novoselovphoto_0031.jpg',
            {1200: 560, 960: 430, 640: 600, 480: 440, 360: 320}, {1200: 640, 960: 520, 640: 420, 480: 320, 360: 260},
            wmode='fixed', radius=4, anim='fadein', name='Фото студии')
    facts = b.group(row, gap=0, wmode='fill', name='Facts')
    items = [('Ежедневно', '10:00 — 21:00, без выходных'),
             ('9 специалистов', 'С медицинским и спортивным образованием'),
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
                   align={1200: 'flex-end', 640: 'flex-start'} if False else 'flex-end', name='Head')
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


if __name__ == '__main__':
    for name in sys.argv[1:]:
        b = globals()[name]()
        open(f'{OUT}/{name}.json', 'w').write(b.json())
        print(name, len(b.els), 'els', len(b.groups), 'groups')
