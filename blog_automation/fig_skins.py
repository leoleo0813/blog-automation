"""그림 스킨 — 2026-11-30 사용자 요청 "계속 같은 형식(구성·구조·스타일·이미지)으로 발행된다. 랜덤으로 새로운 스타일로".

pop_style(남색 띠 + 둥근 막대)만 쓰면 색만 바뀌고 모양이 같아서, 모양 자체가 다른 스킨을 둔다.
스타일 주사위(style_dice)가 글마다 스킨 하나를 고른다(직전 3편과 다르게).

    from blog_automation import fig_skins as fs
    sk = fs.skin('clean', accent='#1f6feb')          # clean / card / editorial / blueprint / pop
    sk.thumbnail(slug, ['연말정산', '환급 언제?'], 'life', '3월 18일 일정')
    sk.bars(name, title, sub, [(이름, 값, 작은글)], source, unit='원')
    sk.compare(name, title, sub, [(큰글자, 제목, [줄...], 색 또는 None)], source)
    sk.steps(name, title, sub, [(큰글자, 설명\\n줄, 강조)], source)

pop 은 기존 pop_style 그대로(테마 색 사용).
"""
from pathlib import Path

from blog_automation.make_illustrated_thumbnail import _esc
from blog_automation import pop_style as _pop

FIG = Path('assets/figures')
THUMB = Path('assets/thumbnails')
SANS, SERIF = 'Noto Sans CJK KR', 'Noto Serif CJK KR'
BRAND = '나도!지식 한입만'


def _t(x, y, text, size, fill, font=SANS, anchor='start', weight=700, extra=''):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{_esc(text)}</text>')


def _w(text, size):
    return sum(size * (0.58 if ord(c) < 128 else 1.0) for c in str(text))


def _tint(c, k):
    """c를 흰색 쪽으로 k(0~1)만큼."""
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(v + (255 - v) * k) for v in (r, g, b))


def _dark(c, k=0.55):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(v * k) for v in (r, g, b))


class Skin:
    name = 'base'
    bg, ink, soft, grid = '#ffffff', '#1d232c', '#6b7280', '#e5e7eb'
    title_font, body_font = SANS, SANS

    def __init__(self, accent='#1f6feb'):
        self.a = accent
        self.pal = [accent, _tint(accent, .45), '#f59f00', '#e8590c', '#2b8a3e']

    # ---- 공통
    def _svg(self, W, H):
        return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', f'<rect width="{W}" height="{H}" fill="{self.bg}"/>']

    def _head(self, s, W, title, sub):
        s.append(_t(64, 96, title, 48, self.ink, self.title_font))
        s.append(_t(66, 140, sub, 28, self.soft, self.body_font, weight=400))
        return 200

    def _foot(self, s, W, H, source):
        s.append(_t(64, H - 28, source, 21, self.soft, self.body_font, weight=400))
        s.append(_t(W - 64, H - 28, BRAND, 21, self.soft, self.body_font, 'end', 500))
        s.append('</svg>')

    def _out(self, path, s):
        if 'naver' in str(path):   # 네이버용 그림에는 티스토리 블로그 이름을 넣지 않는다(2026-12-03 사용자 요청)
            s = [x if BRAND not in x else x.replace(' · ' + _esc(BRAND), '').replace(_esc(BRAND), '') for x in s]
        return _pop._render(path, s)

    # ---- 그림 3종(기본 구현: 가로 막대 / 카드 / 세로 단계)
    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        vmax = max(v for _, v, _ in items)
        n = len(items)
        rowh = min(110, (H - top - 110) / n)
        lx, bx, bw = 64, 330, W - 330 - 200
        for i, (lab, v, small) in enumerate(items):
            y = top + 30 + i * rowh
            s.append(_t(lx, y + 34, lab, 32, self.ink, self.body_font))
            if small:
                s.append(_t(lx, y + 68, small, 23, self.soft, self.body_font, weight=400))
            s.append(f'<rect x="{bx}" y="{y + 8}" width="{bw}" height="40" rx="6" fill="{self.grid}"/>')
            w = max(bw * v / vmax, 10)
            s.append(f'<rect x="{bx}" y="{y + 8}" width="{w:.0f}" height="40" rx="6" fill="{self.pal[i % len(self.pal)] if i == n - 1 else self.a}" '
                     f'fill-opacity="{1 if i == n - 1 else 0.55}"/>')
            s.append(_t(bx + w + 14, y + 40, f'{v:,}{unit}', 32, self.ink, self.title_font))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def compare(self, name, title, sub, cards, source, W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(cards)
        cw = (W - 128 - (n - 1) * 28) / n
        for i, (big, head, lines, c) in enumerate(cards):
            c = c or self.pal[i % len(self.pal)]
            x = 64 + i * (cw + 28)
            s.append(f'<rect x="{x:.0f}" y="{top + 20}" width="{cw:.0f}" height="{H - top - 120}" rx="8" fill="#ffffff" stroke="{self.grid}" stroke-width="2"/>')
            s.append(f'<rect x="{x:.0f}" y="{top + 20}" width="8" height="{H - top - 120}" fill="{c}"/>')
            s.append(_t(x + 36, top + 110, big, 64, c, self.title_font))
            s.append(_t(x + 36, top + 170, head, 34, self.ink, self.title_font))
            for k, ln in enumerate(lines):
                s.append(_t(x + 36, top + 222 + k * 42, ln, 27, self.soft, self.body_font, weight=400))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def steps(self, name, title, sub, events, source, W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(events)
        rowh = (H - top - 100) / n
        x = 120
        s.append(f'<line x1="{x}" y1="{top + 40}" x2="{x}" y2="{top + 40 + rowh * (n - 1)}" stroke="{self.grid}" stroke-width="6"/>')
        for k, (big, desc, hot) in enumerate(events):
            y = top + 40 + k * rowh
            c = self.a if hot else self.soft
            s.append(f'<circle cx="{x}" cy="{y}" r="26" fill="{c}"/>')
            s.append(_t(x, y + 10, str(k + 1), 28, '#ffffff', self.title_font, 'middle'))
            s.append(_t(x + 56, y + 4, big, 34, self.a if hot else self.ink, self.title_font))
            s.append(_t(x + 56, y + 44, desc.replace('\n', ' '), 26, self.soft, self.body_font, weight=400))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def thumbnail(self, slug, lines, track, note=''):
        W, H = 1200, 900
        s = self._svg(W, H)
        s.append(f'<rect x="0" y="0" width="{W}" height="14" fill="{self.a}"/>')
        s.append(_t(80, 130, '생활정보' if track == 'life' else '주식공부', 34, self.a, self.body_font))
        y = 300
        for i, ln in enumerate(lines[:3]):
            size = 112 if len(ln) <= 7 else (96 if len(ln) <= 9 else 80)
            s.append(_t(80, y, ln, size, self.ink if i == 0 else self.a, self.title_font, weight=900))
            y += size + 34
        if note:
            s.append(_t(84, H - 110, note, 40, self.soft, self.body_font, weight=400))
        s.append(_t(W - 80, H - 60, BRAND, 28, self.soft, self.body_font, 'end', 500))
        s.append('</svg>')
        return self._out(THUMB / f'{slug}.svg', s)


class Clean(Skin):
    """흰 바탕·얇은 선·가로 막대. 기본 구현 그대로."""
    name = 'clean'


class Card(Skin):
    """파스텔 바탕 + 둥근 카드 + 큰 숫자 타일. 손글씨 느낌 둥근 글꼴."""
    name = 'card'
    title_font, body_font = 'Jua', 'Jua'

    def __init__(self, accent='#1f6feb'):
        super().__init__(accent)
        self.bg, self.ink, self.soft, self.grid = _tint(accent, .9), _dark(accent, .35), _dark(accent, .6), _tint(accent, .7)

    def _head(self, s, W, title, sub):
        s.append(f'<rect x="40" y="36" width="{W - 80}" height="130" rx="40" fill="#ffffff"/>')
        s.append(_t(W / 2, 104, title, 50, self.ink, self.title_font, 'middle', 400))
        s.append(_t(W / 2, 146, sub, 28, self.soft, self.body_font, 'middle', 400))
        return 200

    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):   # 숫자 타일 + 작은 진행 막대
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(items)
        vmax = max(v for _, v, _ in items)
        cols = 2 if n == 4 else min(n, 3)
        rows = (n + cols - 1) // cols
        tw, th = (W - 80 - (cols - 1) * 24) / cols, (H - top - 110 - (rows - 1) * 24) / rows
        for i, (lab, v, small) in enumerate(items):
            x, y = 40 + (i % cols) * (tw + 24), top + 10 + (i // cols) * (th + 24)
            s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{tw:.0f}" height="{th:.0f}" rx="32" fill="#ffffff"/>')
            s.append(_t(x + 34, y + 58, lab, 32, self.soft, self.body_font, weight=400))
            s.append(_t(x + 34, y + th * .55 + 20, f'{v:,}{unit}', min(72, th * .38), self.ink, self.title_font, weight=400))
            s.append(f'<rect x="{x + 34:.0f}" y="{y + th - 44:.0f}" width="{tw - 68:.0f}" height="14" rx="7" fill="{self.grid}"/>')
            s.append(f'<rect x="{x + 34:.0f}" y="{y + th - 44:.0f}" width="{max((tw - 68) * v / vmax, 14):.0f}" height="14" rx="7" fill="{self.a}"/>')
            if small:
                s.append(_t(x + tw - 34, y + 58, small, 24, self.soft, self.body_font, 'end', 400))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def thumbnail(self, slug, lines, track, note=''):
        W, H = 1200, 900
        s = self._svg(W, H)
        s.append(f'<circle cx="1050" cy="150" r="220" fill="{_tint(self.a, .6)}"/>')
        s.append(f'<circle cx="160" cy="820" r="160" fill="{_tint(self.a, .7)}"/>')
        s.append(f'<rect x="90" y="190" width="{W - 180}" height="520" rx="60" fill="#ffffff"/>')
        y = 340
        for i, ln in enumerate(lines[:3]):
            size = 104 if len(ln) <= 8 else 84
            s.append(_t(W / 2, y, ln, size, self.ink if i == 0 else self.a, self.title_font, 'middle', 400))
            y += size + 40
        if note:
            s.append(f'<rect x="{W / 2 - _w(note, 38) / 2 - 30:.0f}" y="610" width="{_w(note, 38) + 60:.0f}" height="64" rx="32" fill="{self.a}"/>')
            s.append(_t(W / 2, 655, note, 38, '#ffffff', self.body_font, 'middle', 400))
        s.append(_t(W / 2, H - 70, BRAND, 30, self.soft, self.body_font, 'middle', 400))
        s.append('</svg>')
        return self._out(THUMB / f'{slug}.svg', s)


class Editorial(Skin):
    """신문·잡지 느낌: 아이보리 종이, 명조 제목, 굵은 가로줄, 롤리팝(점+선) 차트."""
    name = 'editorial'
    bg, ink, soft, grid = '#faf7f0', '#1b1b1b', '#5c5c5c', '#d8d2c4'
    title_font, body_font = SERIF, SANS

    def _head(self, s, W, title, sub):
        s.append(f'<rect x="64" y="40" width="{W - 128}" height="6" fill="{self.ink}"/>')
        s.append(_t(64, 116, title, 50, self.ink, self.title_font, weight=900))
        s.append(_t(66, 160, sub, 26, self.soft, self.body_font, weight=400))
        s.append(f'<rect x="64" y="182" width="{W - 128}" height="2" fill="{self.ink}"/>')
        return 210

    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):   # 롤리팝
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        vmax = max(v for _, v, _ in items)
        n = len(items)
        rowh = min(110, (H - top - 100) / n)
        bx, bw = 360, W - 360 - 220
        for i, (lab, v, small) in enumerate(items):
            y = top + 40 + i * rowh
            s.append(_t(64, y + 12, lab, 32, self.ink, self.title_font, weight=700))
            if small:
                s.append(_t(64, y + 46, small, 22, self.soft, self.body_font, weight=400))
            s.append(f'<line x1="{bx}" y1="{y}" x2="{bx + bw}" y2="{y}" stroke="{self.grid}" stroke-width="2" stroke-dasharray="4 8"/>')
            w = bw * v / vmax
            s.append(f'<line x1="{bx}" y1="{y}" x2="{bx + w:.0f}" y2="{y}" stroke="{self.ink}" stroke-width="5"/>')
            s.append(f'<circle cx="{bx + w:.0f}" cy="{y}" r="16" fill="{self.a if i == n - 1 else self.ink}"/>')
            s.append(_t(bx + w + 30, y + 12, f'{v:,}{unit}', 32, self.a if i == n - 1 else self.ink, self.title_font, weight=900))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def thumbnail(self, slug, lines, track, note=''):
        W, H = 1200, 900
        s = self._svg(W, H)
        s.append(f'<rect x="70" y="70" width="{W - 140}" height="{H - 140}" fill="none" stroke="{self.ink}" stroke-width="4"/>')
        s.append(_t(W / 2, 170, ('생활정보' if track == 'life' else '주식공부') + ' · ' + BRAND, 30, self.soft, self.body_font, 'middle', 500))
        s.append(f'<rect x="160" y="200" width="{W - 320}" height="3" fill="{self.ink}"/>')
        y = 360
        for i, ln in enumerate(lines[:3]):
            size = 108 if len(ln) <= 8 else 88
            s.append(_t(W / 2, y, ln, size, self.ink if i == 0 else self.a, self.title_font, 'middle', 900))
            y += size + 40
        if note:
            s.append(f'<rect x="160" y="{H - 230}" width="{W - 320}" height="3" fill="{self.ink}"/>')
            s.append(_t(W / 2, H - 160, note, 40, self.ink, self.body_font, 'middle', 500))
        s.append('</svg>')
        return self._out(THUMB / f'{slug}.svg', s)


class Blueprint(Skin):
    """어두운 모눈 바탕 + 흰 선 도면 느낌, 막대는 테두리만 + 빗금."""
    name = 'blueprint'
    title_font, body_font = 'Do Hyeon', SANS

    def __init__(self, accent='#1f6feb'):
        super().__init__(accent)
        self.bg, self.ink, self.soft, self.grid = _dark(accent, .32), '#ffffff', _tint(accent, .55), _dark(accent, .5)

    def _svg(self, W, H):
        s = super()._svg(W, H)
        s.append('<defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse">'
                 f'<path d="M40 0H0V40" fill="none" stroke="{self.grid}" stroke-width="1.5"/></pattern>'
                 '<pattern id="h" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                 f'<rect width="5" height="14" fill="{_tint(self.a, .35)}"/></pattern></defs>')
        s.append(f'<rect width="{W}" height="{H}" fill="url(#g)"/>')
        return s

    def _head(self, s, W, title, sub):
        s.append(f'<rect x="56" y="52" width="{_w(title, 48) + 40:.0f}" height="72" fill="none" stroke="#ffffff" stroke-width="3"/>')
        s.append(_t(76, 104, title, 48, '#ffffff', self.title_font, weight=400))
        s.append(_t(58, 160, sub, 27, self.soft, self.body_font, weight=400))
        return 210

    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):   # 세로 막대(테두리+빗금)
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        base = H - 150
        vmax = max(v for _, v, _ in items)
        n = len(items)
        bw = min(170, (W - 200) // n - 60)
        gap = (W - 120 - n * bw) / (n + 1)
        s.append(f'<line x1="60" y1="{base}" x2="{W - 60}" y2="{base}" stroke="#ffffff" stroke-width="3"/>')
        for i, (lab, v, small) in enumerate(items):
            x = 60 + gap * (i + 1) + bw * i
            h = max((base - top - 70) * v / vmax, 8)
            s.append(f'<rect x="{x:.0f}" y="{base - h:.0f}" width="{bw}" height="{h:.0f}" fill="url(#h)" stroke="#ffffff" stroke-width="3"/>')
            s.append(_t(x + bw / 2, base - h - 18, f'{v:,}{unit}', 36, '#ffffff', self.title_font, 'middle', 400))
            s.append(_t(x + bw / 2, base + 44, lab, 28, '#ffffff', self.body_font, 'middle', 700))
            if small:
                s.append(_t(x + bw / 2, base + 78, small, 22, self.soft, self.body_font, 'middle', 400))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def compare(self, name, title, sub, cards, source, W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(cards)
        cw = (W - 128 - (n - 1) * 28) / n
        for i, (big, head, lines, c) in enumerate(cards):
            x = 64 + i * (cw + 28)
            s.append(f'<rect x="{x:.0f}" y="{top + 20}" width="{cw:.0f}" height="{H - top - 120}" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="10 6"/>')
            s.append(_t(x + cw / 2, top + 120, big, 64, _tint(self.a, .35), self.title_font, 'middle', 400))
            s.append(_t(x + cw / 2, top + 180, head, 34, '#ffffff', self.title_font, 'middle', 400))
            for k, ln in enumerate(lines):
                s.append(_t(x + cw / 2, top + 232 + k * 40, ln, 26, self.soft, self.body_font, 'middle', 500))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def thumbnail(self, slug, lines, track, note=''):
        W, H = 1200, 900
        s = self._svg(W, H)
        s.append(f'<circle cx="980" cy="640" r="230" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="14 10"/>')
        s.append(f'<line x1="980" y1="380" x2="980" y2="900" stroke="{self.soft}" stroke-width="2"/>')
        s.append(_t(80, 140, '[ ' + ('생활정보' if track == 'life' else '주식공부') + ' ]', 36, self.soft, self.body_font, weight=700))
        y = 320
        for i, ln in enumerate(lines[:3]):
            size = 110 if len(ln) <= 8 else 90
            s.append(_t(80, y, ln, size, '#ffffff' if i == 0 else _tint(self.a, .35), self.title_font, weight=400))
            y += size + 36
        if note:
            s.append(_t(84, H - 110, '— ' + note, 40, self.soft, self.body_font, weight=400))
        s.append(_t(W - 80, 140, BRAND, 28, self.soft, self.body_font, 'end', 500))
        s.append('</svg>')
        return self._out(THUMB / f'{slug}.svg', s)


class Pop:
    """기존 pop_style(테마 색)."""
    name = 'pop'

    def __init__(self, accent=None, theme='navy'):
        _pop.set_theme(theme)

    def bars(self, name, title, sub, items, source, unit='', **kw):
        return _pop.bars(name, title, sub, items, source, unit)

    def compare(self, name, title, sub, cards, source, **kw):
        return _pop.compare(name, title, sub, [(b, h, l, c or _pop.SKY) for b, h, l, c in cards], source)

    def steps(self, name, title, sub, events, source, **kw):
        return _pop.steps(name, title, sub, events, source)

    def thumbnail(self, slug, lines, track, note=''):
        return _pop.thumbnail(slug, '|'.join(lines), track, note)


SKINS = {'clean': Clean, 'card': Card, 'editorial': Editorial, 'blueprint': Blueprint, 'pop': Pop}


def skin(name, accent='#1f6feb', theme='navy'):
    cls = SKINS.get(name, Clean)
    return cls(theme=theme) if cls is Pop else cls(accent)


if __name__ == '__main__':   # 견본 만들기: python -m blog_automation.fig_skins <출력폴더>
    import sys
    out = Path(sys.argv[1] if len(sys.argv) > 1 else 'office/work/skin-samples')
    out.mkdir(parents=True, exist_ok=True)
    FIG = THUMB = out
    for n in ('clean', 'card', 'editorial', 'blueprint'):
        sk = skin(n, '#e0662f')
        globals()['FIG'] = globals()['THUMB'] = out
        sk.thumbnail(f'{n}-thumb', ['연말정산 환급', '언제 들어와?'], 'life', '3월 18일 일정')
        sk.bars(f'{n}-bars', '월세별 세액공제', '총급여 5,500만원 이하, 17%', [('월 40만원', 816000, '1년 480만원'), ('월 60만원', 1224000, '1년 720만원'),
                ('월 80만원', 1632000, '1년 960만원'), ('월 100만원', 1700000, '1,000만원 한도')], '자료: 국세청 안내(2026년 11월 기준)', '원')
        sk.compare(f'{n}-compare', '공제율 두 가지', '총급여에 따라 달라요', [('17%', '5,500만원 이하', ['최대 170만원', '종합소득 4,500만원 이하'], None),
                   ('15%', '8,000만원 이하', ['최대 150만원', '종합소득 7,000만원 이하'], None)], '자료: 국세청')
        sk.steps(f'{n}-steps', '신청 순서', '회사 연말정산 기준', [('서류 준비', '임대차계약서·이체 내역', False), ('간소화 확인', '홈택스에서 월세 반영 여부', False),
                 ('회사 제출', '1월 중 제출', True)], '자료: 국세청')
    print(out)
