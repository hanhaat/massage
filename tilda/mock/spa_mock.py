"""Three SPA-block layout options for Anna to choose from (round 4). Static mock, not for the site."""
import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'zero'))
import sections as s1
SPA = s1.SPA
IMG = [s1.CDN + x for x in s1.SPA_IMG]
FONT = '''@font-face{font-family:G;src:url(https://hanhaat.github.io/massage/tilda/fonts/Gilroy-Light.woff2);font-weight:300}
@font-face{font-family:G;src:url(https://hanhaat.github.io/massage/tilda/fonts/Gilroy-Regular.woff2);font-weight:400}
@font-face{font-family:G;src:url(https://hanhaat.github.io/massage/tilda/fonts/Gilroy-Medium.woff2);font-weight:500}'''
CSS = FONT + '''
*{box-sizing:border-box;margin:0;padding:0}body{font-family:G,Arial;background:#2a1e18;color:#efe6da}
section{padding:90px 20px;position:relative}.tag{position:absolute;top:24px;left:24px;background:#c9a27e;color:#241913;font:500 13px G;letter-spacing:.12em;padding:8px 14px;border-radius:99px}
.head{text-align:center;margin-bottom:50px}.ov{font:500 12px G;letter-spacing:.4em;color:#c9a27e;text-transform:uppercase;margin-bottom:20px}
.h{font:300 48px/1.15 G}.w{max-width:1100px;margin:0 auto}.c{color:#c9a27e}.m{color:#bfb2a4}
a.l{color:#c9a27e;font:500 12px G;letter-spacing:.1em;text-transform:uppercase;border-bottom:1px solid rgba(201,162,126,.5);padding-bottom:3px;text-decoration:none}
/* A: menu */
.A{display:grid;grid-template-columns:440px 1fr;gap:60px;align-items:start}.A img{width:100%;height:620px;object-fit:cover;border-radius:18px;position:sticky;top:20px}
.A .row{display:grid;grid-template-columns:1fr auto;gap:6px 24px;padding:18px 0;border-bottom:1px solid rgba(239,230,218,.14)}
.A .row b{font:400 20px G}.A .row span{font:500 15px G;color:#c9a27e;white-space:nowrap}.A .row p{grid-column:1/-1;font:400 13px/1.5 G;color:#bfb2a4}
/* B: carousel */
.B{display:flex;gap:16px;overflow:hidden;margin-right:-20px}.B .card{flex:0 0 300px;height:440px;border-radius:18px;overflow:hidden;position:relative}
.B img{width:100%;height:100%;object-fit:cover}.B .ov2{position:absolute;inset:auto 0 0 0;padding:90px 22px 22px;background:linear-gradient(transparent,rgba(20,12,9,.92))}
.B .ov2 b{display:block;font:400 22px/1.2 G;margin:8px 0 12px}.B .ov2 i{font:500 12px G;letter-spacing:.1em;color:#c9a27e;font-style:normal;text-transform:uppercase}
.arr{display:flex;gap:10px;justify-content:center;margin-top:30px}.arr span{width:52px;height:52px;border-radius:50%;border:1px solid rgba(239,230,218,.35);display:grid;place-items:center;font-size:20px}
/* C: featured + mini cards */
.C1{display:grid;grid-template-columns:1.25fr 1fr;border-radius:20px;overflow:hidden;background:#35271f;margin-bottom:24px}.C1 img{width:100%;height:420px;object-fit:cover}
.C1 div{padding:48px}.C1 b{display:block;font:300 36px/1.15 G;margin:14px 0 18px}.C1 p{font:400 15px/1.6 G;color:#bfb2a4;margin-bottom:26px}
.C2{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.C2 div{background:#35271f;border-radius:16px;overflow:hidden}
.C2 img{width:100%;height:150px;object-fit:cover}.C2 b{display:block;font:400 16px/1.25 G;padding:14px 14px 6px;min-height:58px}.C2 i{display:block;font:500 11px G;letter-spacing:.08em;color:#c9a27e;padding:0 14px 16px;font-style:normal;text-transform:uppercase}
'''
def head():
    return '<div class="head"><div class="ov">СПА-программы</div><div class="h">Ритуалы для тела и мыслей</div></div>'
def A():
    rows = ''.join(f'<div class="row"><b>{t}</b><span>{d} · {p}</span><p>{it[0].upper()+it[1:]}</p></div>' for t, d, p, it in SPA[:7])
    return f'<section><div class="tag">ВАРИАНТ 1 · МЕНЮ</div>{head()}<div class="w A"><img src="{IMG[3]}"><div>{rows}<p class="m" style="margin-top:20px;font-size:13px">…ещё 4 программы ниже</p></div></div></section>'
def B():
    cards = ''.join(f'<div class="card"><img src="{IMG[i]}"><div class="ov2"><i>{d} · {p}</i><b>{t}</b><a class="l" href="#">Подробнее →</a></div></div>' for i, (t, d, p, it) in enumerate(SPA[:5]))
    return f'<section><div class="tag">ВАРИАНТ 2 · КАРУСЕЛЬ</div>{head()}<div class="w"><div class="B">{cards}</div><div class="arr"><span>←</span><span>→</span></div></div></section>'
def C():
    t, d, p, it = SPA[7]
    mini = ''.join(f'<div><img src="{IMG[i]}"><b>{SPA[i][0]}</b><i>{SPA[i][1]} · {SPA[i][2]}</i></div>' for i in [0, 1, 3, 6, 10])
    return (f'<section><div class="tag">ВАРИАНТ 3 · ГЛАВНАЯ ПРОГРАММА + СЕТКА</div>{head()}<div class="w"><div class="C1"><img src="{IMG[7]}"><div>'
            f'<span class="ov" style="letter-spacing:.3em">Хит студии</span><b>{t}</b><p>{it[0].upper()+it[1:]}</p><span class="c" style="font:500 15px G">{d} · {p}</span><br><br><a class="l" href="#">Записаться →</a></div></div>'
            f'<div class="C2">{mini}</div></div></section>')
html = f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{A()}{B()}{C()}</body></html>'
open(os.path.join(os.path.dirname(__file__), 'spa-variants.html'), 'w').write(html)
print(len(html))
