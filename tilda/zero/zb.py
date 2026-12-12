"""Tiny builder for Tilda Zero Block JSON with autolayout (flex)."""
import json, itertools

RES = [960, 640, 480, 360]          # base = 1200
W = {1200: 1160, 960: 900, 640: 600, 480: 440, 360: 320}
NIGHT, CARD, CREAM, MUTED, SOFT, LINE = '#0e0809', '#17100f', '#efe4d6', '#a89f95', '#cfc4b6', '#efe4d6'
FONT = 'MM Gilroy'
_ids = itertools.count(1)
BASE_ID = 1797100000000000


def nid():
    return str(BASE_ID + next(_ids))


def per_res(key, val):
    """val: scalar or dict {1200:..,960:..}. Returns dict of fields."""
    out = {}
    if isinstance(val, dict):
        out[key] = str(val[1200])
        for r in RES:
            if r in val:
                out[f'{key}-res-{r}'] = str(val[r])
    else:
        out[key] = str(val)
    return out


class Builder:
    def __init__(self, bg=NIGHT, pad=(120, 20, 120, 20), pad_m=(80, 20, 80, 20), gap=60, gap_m=40):
        self.els, self.groups, self.top = [], [], 0
        self.ab = {
            'ab_height': '800', 'ab_bgcolor': bg, 'ab_filteropacity': '0.5', 'ab_filteropacity2': '0.5',
            'ab_bgattachment': 'scroll', 'ab_bgposition': 'center center', 'ab_valign': 'center',
            'ab_upscale': 'grid', 'ab_padding': '%dpx %dpx %dpx %dpx' % pad,
            'ab_padding-res-480': '%dpx %dpx %dpx %dpx' % pad_m,
            'ab_flex': 'auto', 'ab_flexdirection': 'column', 'ab_flexgapy': str(gap),
            'ab_flexgapy-res-480': str(gap_m), 'ab_flexgapy-res-360': str(gap_m),
            'ab_flexalignitems': 'center', 'ab_flexjustifycontent': 'flex-start',
            'ab_flexaligncontent': 'flex-start', 'ab_heightmode': 'hug', 'ab_flexcontainer': 'window',
            'ab_screens': '360,480,640,960,1200',
        }
        for r in RES:
            self.ab[f'ab_height-res-{r}'] = '800'

    def _z(self):
        self.z = getattr(self, 'z', 2000) - 1
        return self.z

    def _box(self, parent, width, height, wmode='fill', hmode='hug'):
        self.top += 10
        d = {'top': str(self.top), 'left': '20', 'leftunits': 'px', 'topunits': 'px',
             'widthunits': 'px', 'heightunits': 'px', 'margin': '0 0 0 0', 'hidden': 'n',
             'widthmode': wmode, 'heightmode': hmode}
        if isinstance(wmode, dict):
            d.update(per_res('widthmode', wmode))
        d.update(per_res('width', width))
        d.update(per_res('height', height))
        for r in RES:
            d.setdefault(f'top-res-{r}', str(self.top))
            d.setdefault(f'left-res-{r}', '20')
        if parent:
            d['groupid'] = parent
        return d

    def group(self, parent=None, direction='column', gap=20, width=None, wmode='fill', align='flex-start',
              justify='flex-start', wrap=False, name='Group', padding='0 0 0 0', bg=None, radius=0, hmode='hug', height=10):
        g = self._box(parent, width or dict(W), height, wmode, hmode)
        g.update({'id': nid(), 'name': name, 'type': 'physical', 'flex': 'auto', 'padding': padding,
                  'flexaligncontent': 'flex-start',
                  'overflow': 'visible visible', 'borderradius': f'{radius}px {radius}px {radius}px {radius}px',
                  'zindex': self._z()})
        g.update(per_res('flexdirection', direction))
        g.update(per_res('flexalignitems', align))
        g.update(per_res('flexjustifycontent', justify))
        gk = 'flexgapy' if (direction if isinstance(direction, str) else direction[1200]) == 'column' else 'flexgapx'
        g.update(per_res(gk, gap))
        if isinstance(direction, dict):
            # also provide the other gap for switched breakpoints
            g.update(per_res('flexgapy' if gk == 'flexgapx' else 'flexgapx', gap))
        if wrap:
            g['flexwrap'] = 'wrap'
            g.update(per_res('flexgapy', gap))
        if bg:
            g['bgcolor'] = bg
        if parent is None:
            g.pop('groupid', None)
        self.groups.append(g)
        return g['id']

    def text(self, parent, html, size, color=CREAM, weight=300, lh=1.3, ls=0, upper=False, width=None,
             wmode='fill', align='left', link=None, anim=None, name=None, font=None, italic=False):
        e = self._box(parent, width or dict(W), 40, wmode, 'hug')
        e.update({'elem_id': nid(), 'elem_type': 'text', 'text': html, 'color': color, 'fontfamily': font or FONT,
                  'fontweight': str(weight), 'lineheight': str(lh), 'textfit': 'autoheight', 'valign': 'top',
                  'align': align, 'padding': '0 0 0 0', 'zindex': self._z()})
        e.update(per_res('fontsize', size))
        if ls:
            e['letterspacing'] = str(ls)
        if upper:
            e['text'] = html.upper()
        if link:
            e['link'] = link
        if name:
            e['layer'] = name
        if italic:
            e['text'] = '<em>' + e['text'] + '</em>'
        self._anim(e, anim)
        self.els.append(e)
        return e['elem_id']

    def image(self, parent, url, width, height, wmode='fill', radius=0, anim=None, name=None, link=None, br=None):
        e = self._box(parent, width, height, wmode, 'fixed')
        e.update({'elem_id': nid(), 'elem_type': 'image', 'img': url, 'imagefit': 'cover',
                  'imageposition': 'center center', 'borderradius': br or f'{radius}px {radius}px {radius}px {radius}px',
                  'zindex': self._z(), 'filewidth': '1200', 'fileheight': '800'})
        if name:
            e['layer'] = name
        if link:
            e['link'] = link
        self._anim(e, anim)
        self.els.append(e)
        return e['elem_id']

    def line(self, parent, opacity=0.16, width=None, color=None):
        e = self._box(parent, width or dict(W), 1, 'fill', 'fixed')
        e.update({'elem_id': nid(), 'elem_type': 'shape', 'figure': 'rectangle', 'bgcolor': color or LINE,
                  'opacity': str(opacity), 'borderradius': '0px 0px 0px 0px', 'zindex': self._z()})
        self.els.append(e)
        return e['elem_id']

    def button(self, parent, caption, link, width=240, height=54, filled=False, anim=None, dark=False):
        e = self._box(parent, width, height, 'fixed', 'fixed')
        e.update({'elem_id': nid(), 'elem_type': 'button', 'caption': caption.upper(), 'link': link,
                  'color': NIGHT if filled else CREAM, 'bgcolor': CREAM if filled else '',
                  'bordercolor': CREAM, 'borderwidth': '1', 'borderradius': '30', 'borderstyle': 'solid',
                  'fontfamily': FONT, 'fontsize': '13', 'fontweight': '500', 'letterspacing': '2',
                  'align': 'center',
                  'bgcolorhover': CREAM if not filled else 'transparent', 'colorhover': CREAM if filled else NIGHT,
                  'speedhover': '0.3', 'zindex': self._z()})
        if dark:  # dark pill on light background
            e.update({'color': CREAM if filled else NIGHT, 'bgcolor': NIGHT if filled else '', 'bordercolor': NIGHT,
                      'bgcolorhover': 'transparent' if filled else NIGHT, 'colorhover': NIGHT if filled else CREAM})
        if link.startswith('http'):
            e['linktarget'] = '_blank'
        self._anim(e, anim)
        self.els.append(e)
        return e['elem_id']

    @staticmethod
    def _anim(e, anim):
        if not anim:
            return
        style, delay = (anim, 0) if isinstance(anim, str) else anim[:2]
        dur = anim[2] if isinstance(anim, tuple) and len(anim) > 2 else 1
        e.update({'animstyle': style, 'animduration': str(dur), 'animdelay': str(delay), 'animdistance': '40',
                  'animscale': '', 'animtriggeroffset': '', 'animprx': '', 'animsbs': ''})

    def prx(self, eid, speed):
        """Scroll parallax on an element (speed 80-120, 100 = none)."""
        for e in self.els:
            if e['elem_id'] == eid:
                e.update({'animprx': 'scroll', 'animprxs': str(speed), 'animprxo': '', 'animprxdx': '', 'animprxdy': ''})

    def json(self):
        d = {str(i): e for i, e in enumerate(self.els)}
        d['groups'] = self.groups
        d.update(self.ab)
        d['meta'] = {'migrations': {'elements': {'form': 3, 'image-fit': 1, 'feeds-tile': 1, 'gallery': 2},
                                    'artboard': {'screens': 2}}}
        return json.dumps(d, ensure_ascii=False)


def overline(b, parent, txt, anim='fadeinup'):
    return b.text(parent, txt, {1200: 13, 360: 12}, color=MUTED, weight=500, ls=3, upper=True, anim=anim)


def heading(b, parent, html, anim=('fadeinup', 0.1), size=None):
    return b.text(parent, html, size or {1200: 48, 960: 42, 640: 36, 360: 30}, weight=300, lh=1.15, anim=anim)
