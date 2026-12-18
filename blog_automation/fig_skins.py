"""그림 스킨 — 2026-11-30 사용자 요청 "계속 같은 형식(구성·구조·스타일·이미지)으로 발행된다. 랜덤으로 새로운 스타일로".

pop_style(남색 띠 + 둥근 막대)만 쓰면 색만 바뀌고 모양이 같아서, 모양 자체가 다른 스킨을 둔다.
스타일 주사위(style_dice)가 글마다 스킨 하나를 고른다(직전 3편과 다르게).

v2(2026-12-18 사용자 요청 "일러스트 적용된 썸네일로 반영 + 글자 썸네일·본문 그림도 다듬고 퀄리티 향상"):
- 썸네일: art=장면 이름(또는 True=제목으로 자동 고르기)이면 오른쪽에 scene_art 일러스트, 왼쪽에 제목.
  art 없이 만들면 글자 썸네일(다듬은 판: 분류 알약, 형광 밑줄, 메모 배지, 장식 도형, 글자 폭 자동 맞춤).
- 본문 그림: 그림자 카드, 그라데이션 막대, 강조 항목 배지, 글머리 점, 단계 카드, 출처 구분선, 긴 글자 자동 축소.

    from blog_automation import fig_skins as fs
    sk = fs.skin('clean', accent='#1f6feb')          # clean / card / editorial / blueprint / pop
    sk.thumbnail(slug, ['연말정산', '환급 언제?'], 'life', '3월 18일 일정', art=True)   # art=None 이면 글자 썸네일
    sk.bars(name, title, sub, [(이름, 값, 작은글)], source, unit='원')
    sk.compare(name, title, sub, [(큰글자, 제목, [줄...], 색 또는 None)], source)
    sk.steps(name, title, sub, [(큰글자, 설명\\n줄, 강조)], source)

pop 은 기존 pop_style 그대로(테마 색 사용).
"""
from pathlib import Path

from blog_automation.make_illustrated_thumbnail import _esc
from blog_automation import pop_style as _pop
from blog_automation import scene_art as _sa

FIG = Path('assets/figures')
THUMB = Path('assets/thumbnails')
SANS, SERIF = 'Noto Sans CJK KR', 'Noto Serif CJK KR'
BRAND = '나도!지식 한입만'


def _t(x, y, text, size, fill, font=SANS, anchor='start', weight=700, extra=''):
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-family="{font}" font-size="{size:.0f}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{_esc(text)}</text>')


def _w(text, size):
    return sum(size * (0.3 if c == ' ' else 0.58 if ord(c) < 128 else 0.96) for c in str(text))


def _fit(text, maxw, smax, smin=20):
    """글자가 maxw 안에 들어가는 가장 큰 크기."""
    w1 = _w(text, 1) or 1
    return max(smin, min(smax, maxw / w1))


def _wrap(lines, maxw, smax, smin=62, most=3):
    """너무 긴 줄은 가운데 띄어쓰기에서 나눈다(최대 3줄)."""
    out = [str(x) for x in lines if str(x).strip()][:most]
    while len(out) < most:
        k = max(range(len(out)), key=lambda i: _w(out[i], 1))
        ln = out[k]
        if _w(ln, smin) <= maxw or ' ' not in ln:
            break
        sp = [i for i, c in enumerate(ln) if c == ' ']
        cut = min(sp, key=lambda i: abs(i - len(ln) / 2))
        out[k:k + 1] = [ln[:cut], ln[cut + 1:]]
    return out


def _tint(c, k):
    """c를 흰색 쪽으로 k(0~1)만큼."""
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(v + (255 - v) * k) for v in (r, g, b))


def _dark(c, k=0.55):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(v * k) for v in (r, g, b))


def _track(track):
    return '생활정보' if track == 'life' else '주식공부'


def _scene_name(art, lines):
    if not art:
        return None
    return _sa.topic_scene(' '.join(lines)) if art is True else str(art)


class Skin:
    name = 'base'
    bg, ink, soft, grid = '#ffffff', '#1d232c', '#6b7280', '#e5e7eb'
    title_font, body_font = SANS, SANS
    tw, bw = 800, 400            # 제목·본문 굵기(한 굵기뿐인 글꼴은 400)
    card_bg, card_line, card_dash, shadow = '#ffffff', '#e9ecef', '', True
    panel = '#f6f7f9'            # 본문 그림 바탕(카드가 떠 보이게)
    pen = 'flat'

    def __init__(self, accent='#1f6feb'):
        self.a = accent
        self.pal = [accent, '#f08c00', '#2b8a3e', '#e8590c', '#7048e8']

    # ---- 공통
    def _defs(self):
        a = self.a
        return ('<defs>'
                '<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#000" flood-opacity=".10"/></filter>'
                f'<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{_tint(a, .35)}"/><stop offset="1" stop-color="{a}"/></linearGradient>'
                f'<linearGradient id="barv" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{_tint(a, .35)}"/><stop offset="1" stop-color="{a}"/></linearGradient>'
                '</defs>')

    def _svg(self, W, H, fig=True):
        return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', self._defs(),
                f'<rect width="{W}" height="{H}" fill="{self.panel if fig else self.bg}"/>']

    def _sh(self):
        return ' filter="url(#sh)"' if self.shadow else ''

    def _card(self, x, y, w, h, rx=18, fill=None, line=None, extra=''):
        dash = f' stroke-dasharray="{self.card_dash}"' if self.card_dash else ''
        ln = line or self.card_line
        return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill or self.card_bg}" '
                f'stroke="{ln}" stroke-width="{2 if ln != "none" else 0}"{dash}{self._sh()} {extra}/>')

    def _hot_fill(self):
        return _tint(self.a, .92)

    def _hot_ink(self):
        return self.a

    def _head(self, s, W, title, sub):
        s.append(f'<rect x="64" y="58" width="10" height="58" rx="5" fill="{self.a}"/>')
        s.append(_t(94, 104, title, _fit(title, W - 180, 46, 30), self.ink, self.title_font, weight=self.tw))
        s.append(_t(96, 150, sub, _fit(sub, W - 180, 26, 18), self.soft, self.body_font, weight=self.bw))
        return 196

    def _foot(self, s, W, H, source):
        s.append(f'<path d="M64 {H - 66} H{W - 64}" stroke="{self.grid}" stroke-width="2"/>')
        s.append(_t(64, H - 30, source, _fit(source, W - 420, 21, 15), self.soft, self.body_font, weight=400))
        s.append(_t(W - 64, H - 30, BRAND, 21, self.soft, self.body_font, 'end', 400))
        s.append('</svg>')

    def _out(self, path, s):
        if 'naver' in str(path):   # 네이버용 그림에는 티스토리 블로그 이름을 넣지 않는다(2026-12-03 사용자 요청)
            s = [x if BRAND not in x else x.replace(' · ' + _esc(BRAND), '').replace(_esc(BRAND), '') for x in s]
        return _pop._render(path, s)

    def _badge(self, s, x, y, text, fill, ink='#ffffff', size=22, anchor='start'):
        w = _w(text, size) + 28
        x0 = x - w if anchor == 'end' else (x - w / 2 if anchor == 'middle' else x)
        s.append(f'<rect x="{x0:.0f}" y="{y - size - 6:.0f}" width="{w:.0f}" height="{size + 16:.0f}" rx="{(size + 16) / 2:.0f}" fill="{fill}"/>')
        s.append(_t(x0 + w / 2, y + 1, text, size, ink, self.body_font, 'middle', 700 if self.bw != 400 or self.body_font == SANS else 400))

    # ---- 그림 3종(기본 구현: 가로 막대 / 카드 / 세로 단계)
    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        vmax = max(v for _, v, _ in items) or 1
        n = len(items)
        s.append(self._card(48, top, W - 96, H - top - 92, 22))
        rowh = min(112, (H - top - 140) / n)
        lx, bx = 88, 360
        vw = max(_w(f'{v:,}{unit}', 30) for _, v, _ in items)
        bw = W - 48 - 36 - bx - vw - 16          # 값 글자가 카드 안에 들어가게
        for i, (lab, v, small) in enumerate(items):
            y = top + 34 + i * rowh + (rowh - 60) / 2
            hot = i == n - 1 or v == vmax
            s.append(_t(lx, y + 30, lab, _fit(lab, bx - lx - 24, 30, 20), self.ink, self.body_font, weight=self.tw if hot else 600 if self.bw != 400 else 400))
            if small:
                s.append(_t(lx, y + 60, small, _fit(small, bx - lx - 24, 21, 15), self.soft, self.body_font, weight=400))
            s.append(f'<rect x="{bx}" y="{y + 6}" width="{bw}" height="38" rx="19" fill="{_tint(self.a, .9)}"/>')
            w = max(bw * v / vmax, 38)
            s.append(f'<rect x="{bx}" y="{y + 6}" width="{w:.0f}" height="38" rx="19" fill="{"url(#bar)" if hot else _tint(self.a, .55)}"/>')
            s.append(f'<rect x="{bx + 10}" y="{y + 12}" width="{max(w - 20, 4):.0f}" height="8" rx="4" fill="#ffffff" opacity=".28"/>')
            s.append(_t(bx + w + 16, y + 38, f'{v:,}{unit}', 30, self.a if hot else self.ink, self.title_font, weight=self.tw))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def compare(self, name, title, sub, cards, source, W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(cards)
        gap = 28
        cw = (W - 128 - (n - 1) * gap) / n
        avail = H - top - 100
        ch = min(avail, 290 + 46 * max(len(c[2]) for c in cards))
        for i, (big, head, lines, c) in enumerate(cards):
            c = c or self.pal[i % len(self.pal)]
            x = 64 + i * (cw + gap)
            y = top + (avail - ch) / 2
            s.append(self._card(x, y, cw, ch, 22))
            s.append(f'<path d="M{x:.0f} {y + 22:.0f} a22 22 0 0 1 22 -22 h{cw - 44:.0f} a22 22 0 0 1 22 22 v14 h{-cw:.0f} z" fill="{c}"/>')
            s.append(f'<circle cx="{x + cw - 60:.0f}" cy="{y + 112:.0f}" r="44" fill="{_tint(c, .88)}"/>')
            s.append(_t(x + 36, y + 128, big, _fit(big, cw - 72, 66, 34), c, self.title_font, weight=self.tw))
            s.append(_t(x + 36, y + 186, head, _fit(head, cw - 72, 32, 20), self.ink, self.title_font, weight=self.tw))
            s.append(f'<path d="M{x + 36:.0f} {y + 212:.0f} h{cw - 72:.0f}" stroke="{self.grid}" stroke-width="2"/>')
            for k, ln in enumerate(lines):
                yy = y + 256 + k * 46
                s.append(f'<circle cx="{x + 44:.0f}" cy="{yy - 9:.0f}" r="6" fill="{c}"/>')
                s.append(_t(x + 62, yy, ln, _fit(ln, cw - 100, 26, 17), self.soft, self.body_font, weight=self.bw))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def steps(self, name, title, sub, events, source, W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(events)
        rowh = (H - top - 110) / n
        x = 112
        cardh = min(rowh - 18, 110)
        s.append(f'<line x1="{x}" y1="{top + 10 + cardh / 2:.0f}" x2="{x}" y2="{top + 10 + rowh * (n - 1) + cardh / 2:.0f}" stroke="{_tint(self.a, .6)}" stroke-width="6" stroke-dasharray="2 12" stroke-linecap="round"/>')
        for k, (big, desc, hot) in enumerate(events):
            y = top + 10 + k * rowh
            cy = y + cardh / 2
            c = self.a if hot else _tint(self.a, .45)
            s.append(self._card(x + 56, y, W - x - 56 - 64, cardh, 18, fill=self._hot_fill() if hot else None,
                                line=self._hot_ink() if hot else None))
            s.append(f'<circle cx="{x}" cy="{cy:.0f}" r="32" fill="{c}"{self._sh()}/><circle cx="{x}" cy="{cy:.0f}" r="24" fill="none" stroke="#ffffff" stroke-width="2" opacity=".6"/>')
            s.append(_t(x, cy + 11, str(k + 1), 30, '#ffffff', self.title_font, 'middle', self.tw))
            d = desc.replace('\n', ' ')
            s.append(_t(x + 88, cy - 6, big, _fit(big, W - x - 300, 32, 20), self._hot_ink() if hot else self.ink, self.title_font, weight=self.tw))
            s.append(_t(x + 88, cy + 32, d, _fit(d, W - x - 220, 24, 16), self.soft, self.body_font, weight=self.bw))
            if hot:
                self._badge(s, W - 92, cy - 4, '핵심', self.a, size=22, anchor='end')
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    # ---- 썸네일
    def _title_block(self, s, x, y, lines, maxw, anchor='start', mark=True, colors=None, smax=112, weight=None, font=None):
        """제목 줄들. 둘째 줄에 형광 밑줄. 끝 y를 돌려준다."""
        colors = colors or (self.ink, self.a, self.a)
        lines = _wrap(lines, maxw, smax)
        size = min(_fit(ln, maxw, smax, 40) for ln in lines)   # 모든 줄 같은 크기(작은 줄 아래 큰 줄이 겹치지 않게)
        if len(lines) >= 3:
            size = min(size, smax * .72)
        for i, ln in enumerate(lines):
            if i and mark:
                lw = _w(ln, size)
                x0 = x - lw / 2 if anchor == 'middle' else x
                s.append(f'<rect x="{x0 - 6:.0f}" y="{y - size * .34:.0f}" width="{lw + 12:.0f}" height="{size * .34:.0f}" rx="6" fill="{_tint(self.a, .72)}" opacity=".85"/>')
            s.append(_t(x, y, ln, size, colors[min(i, len(colors) - 1)], font or self.title_font, anchor, weight or self.tw))
            y += size + 30
        return y

    def _art(self, s, art, x, y, w, frame='#ffffff', rx=34):
        """일러스트 판(400x420 장면을 w 폭에 맞춘다)."""
        k = w / 400
        h = 420 * k
        s.append(f'<rect x="{x - 10:.0f}" y="{y - 10:.0f}" width="{w + 20:.0f}" height="{h + 20:.0f}" rx="{rx + 8}" fill="{frame}" filter="url(#sh)"/>')
        s.append(_sa.scene(art, x, y, k, pen=self.pen, accent=self.a, seed=art))
        return h

    def thumbnail(self, slug, lines, track, note='', art=None):
        W, H = 1200, 900
        art = _scene_name(art, lines)
        s = self._svg(W, H, fig=False)
        a = self.a
        # 장식: 오른쪽 위 큰 원, 왼쪽 아래 점 무늬
        s.append(f'<circle cx="{W - 40}" cy="60" r="260" fill="{_tint(a, .9)}"/><circle cx="{W - 120}" cy="150" r="120" fill="{_tint(a, .8)}" opacity=".6"/>')
        s.append(''.join(f'<circle cx="{70 + c * 26}" cy="{H - 210 + r * 26}" r="4" fill="{_tint(a, .7)}"/>' for r in range(4) for c in range(6)))
        s.append(f'<rect x="0" y="0" width="{W}" height="16" fill="{a}"/>')
        self._badge(s, 80, 142, _track(track), _tint(a, .85), a, 30)
        if art:
            self._art(s, art, 690, 210, 440)
            end = self._title_block(s, 80, 330, lines, 570, smax=104)
        else:
            end = self._title_block(s, 80, 350, lines, W - 160, smax=128)
        if note:
            nsz = 38
            nw = min(_w(note, nsz) + 78, (560 if art else W - 160))
            nsz = _fit(note, nw - 78, 38, 24)
            y0 = max(end + 10, H - 220)
            s.append(f'<rect x="80" y="{y0:.0f}" width="{nw:.0f}" height="76" rx="38" fill="#ffffff" stroke="{a}" stroke-width="3"{self._sh()}/>')
            s.append(f'<circle cx="118" cy="{y0 + 38:.0f}" r="10" fill="{a}"/>')
            s.append(_t(142, y0 + 38 + nsz * .36, note, nsz, self.ink, self.body_font, weight=600 if self.body_font == SANS else 400))
        s.append(_t(W - 80, H - 54, BRAND, 28, self.soft, self.body_font, 'end', 400))
        s.append('</svg>')
        return self._out(THUMB / f'{slug}.svg', s)


class Clean(Skin):
    """흰 바탕·얇은 선·가로 막대. 기본 구현 그대로."""
    name = 'clean'


class Card(Skin):
    """파스텔 바탕 + 둥근 카드 + 큰 숫자 타일. 손글씨 느낌 둥근 글꼴."""
    name = 'card'
    title_font, body_font = 'Jua', 'Jua'
    tw = bw = 400
    card_line = 'none'

    def __init__(self, accent='#1f6feb'):
        super().__init__(accent)
        self.bg, self.ink, self.soft, self.grid = _tint(accent, .9), _dark(accent, .35), _dark(accent, .6), _tint(accent, .7)
        self.panel = self.bg

    def _head(self, s, W, title, sub):
        s.append(f'<rect x="40" y="34" width="{W - 80}" height="132" rx="44" fill="#ffffff"{self._sh()}/>')
        s.append(f'<circle cx="96" cy="100" r="26" fill="{_tint(self.a, .75)}"/><circle cx="{W - 96}" cy="100" r="26" fill="{_tint(self.a, .75)}"/>')
        s.append(_t(W / 2, 102, title, _fit(title, W - 280, 50, 30), self.ink, self.title_font, 'middle', 400))
        s.append(_t(W / 2, 144, sub, _fit(sub, W - 280, 27, 18), self.soft, self.body_font, 'middle', 400))
        return 200

    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):   # 숫자 타일 + 작은 진행 막대
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(items)
        vmax = max(v for _, v, _ in items) or 1
        cols = 2 if n == 4 else min(n, 3)
        rows = (n + cols - 1) // cols
        tw, th = (W - 80 - (cols - 1) * 24) / cols, (H - top - 110 - (rows - 1) * 24) / rows
        for i, (lab, v, small) in enumerate(items):
            x, y = 40 + (i % cols) * (tw + 24), top + 10 + (i // cols) * (th + 24)
            hot = v == vmax
            s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{tw:.0f}" height="{th:.0f}" rx="32" fill="#ffffff"{self._sh()}/>')
            s.append(_t(x + 34, y + 58, lab, _fit(lab, tw * .6, 32, 20), self.soft, self.body_font, weight=400))
            val = f'{v:,}{unit}'
            s.append(_t(x + 34, y + th * .55 + 20, val, _fit(val, tw - 68, min(72, th * .38), 26), self.a if hot else self.ink, self.title_font, weight=400))
            s.append(f'<rect x="{x + 34:.0f}" y="{y + th - 44:.0f}" width="{tw - 68:.0f}" height="16" rx="8" fill="{self.grid}"/>')
            s.append(f'<rect x="{x + 34:.0f}" y="{y + th - 44:.0f}" width="{max((tw - 68) * v / vmax, 16):.0f}" height="16" rx="8" fill="url(#bar)"/>')
            if small:
                s.append(_t(x + tw - 34, y + 58, small, _fit(small, tw * .35, 24, 15), self.soft, self.body_font, 'end', 400))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def thumbnail(self, slug, lines, track, note='', art=None):
        W, H = 1200, 900
        art = _scene_name(art, lines)
        s = self._svg(W, H, fig=False)
        a = self.a
        s.append(f'<circle cx="1060" cy="120" r="230" fill="{_tint(a, .6)}"/><circle cx="140" cy="840" r="170" fill="{_tint(a, .7)}"/>')
        s.append(''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" opacity=".7"/>' for cx, cy, r in ((210, 120, 14), (980, 820, 18), (1120, 520, 10), (70, 420, 9))))
        if art:
            s.append(f'<rect x="60" y="150" width="620" height="600" rx="60" fill="#ffffff"{self._sh()}/>')
            self._badge(s, 370, 238, _track(track), _tint(a, .82), _dark(a, .45), 30, 'middle')
            end = self._title_block(s, 370, 380, lines, 540, 'middle', colors=(self.ink, a), smax=96, weight=400)
            self._art(s, art, 720, 200, 420, frame='#ffffff', rx=40)
        else:
            s.append(f'<rect x="90" y="170" width="{W - 180}" height="560" rx="64" fill="#ffffff"{self._sh()}/>')
            self._badge(s, W / 2, 262, _track(track), _tint(a, .82), _dark(a, .45), 30, 'middle')
            end = self._title_block(s, W / 2, 400, lines, W - 300, 'middle', colors=(self.ink, a), smax=112, weight=400)
        if note:
            cx = 370 if art else W / 2
            nsz = _fit(note, (520 if art else 800), 38, 24)
            nw = _w(note, nsz) + 64
            y0 = min(max(end - 20, 560), 650)
            s.append(f'<rect x="{cx - nw / 2:.0f}" y="{y0:.0f}" width="{nw:.0f}" height="66" rx="33" fill="{a}"/>')
            s.append(_t(cx, y0 + 33 + nsz * .36, note, nsz, '#ffffff', self.body_font, 'middle', 400))
        s.append(_t(W / 2, H - 60, BRAND, 30, self.soft, self.body_font, 'middle', 400))
        s.append('</svg>')
        return self._out(THUMB / f'{slug}.svg', s)


class Editorial(Skin):
    """신문·잡지 느낌: 아이보리 종이, 명조 제목, 굵은 가로줄, 롤리팝(점+선) 차트."""
    name = 'editorial'
    bg, ink, soft, grid = '#faf7f0', '#1b1b1b', '#5c5c5c', '#d8d2c4'
    title_font, body_font = SERIF, SANS
    tw = 900
    card_bg, card_line, shadow = '#fffdf8', '#1b1b1b', False
    panel = '#faf7f0'

    def _head(self, s, W, title, sub):
        s.append(f'<rect x="64" y="40" width="{W - 128}" height="6" fill="{self.ink}"/><rect x="64" y="50" width="{W - 128}" height="1.5" fill="{self.ink}"/>')
        s.append(_t(64, 118, title, _fit(title, W - 128, 50, 30), self.ink, self.title_font, weight=900))
        s.append(_t(66, 162, sub, _fit(sub, W - 128, 26, 18), self.soft, self.body_font, weight=400, extra='font-style="italic"'))
        s.append(f'<rect x="64" y="184" width="{W - 128}" height="2" fill="{self.ink}"/>')
        return 212

    def _foot(self, s, W, H, source):
        s.append(f'<rect x="64" y="{H - 66}" width="{W - 128}" height="1.5" fill="{self.ink}"/>')
        s.append(_t(64, H - 30, source, _fit(source, W - 420, 21, 15), self.soft, self.body_font, weight=400))
        s.append(_t(W - 64, H - 30, BRAND, 21, self.soft, self.title_font, 'end', 700))
        s.append('</svg>')

    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):   # 롤리팝
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        vmax = max(v for _, v, _ in items) or 1
        n = len(items)
        rowh = min(110, (H - top - 110) / n)
        bx = 380
        bw = W - 64 - bx - 32 - max(_w(f'{v:,}{unit}', 31) for _, v, _ in items) - 8
        for k in range(5):
            gx = bx + bw * k / 4
            s.append(f'<line x1="{gx:.0f}" y1="{top + 14}" x2="{gx:.0f}" y2="{top + 30 + rowh * n - 20:.0f}" stroke="{self.grid}" stroke-width="1.5"/>')
        for i, (lab, v, small) in enumerate(items):
            y = top + 50 + i * rowh
            hot = v == vmax
            s.append(_t(64, y + 10, lab, _fit(lab, bx - 90, 30, 20), self.ink, self.title_font, weight=700))
            if small:
                s.append(_t(64, y + 42, small, _fit(small, bx - 90, 21, 15), self.soft, self.body_font, weight=400))
            w = bw * v / vmax
            s.append(f'<line x1="{bx}" y1="{y}" x2="{bx + w:.0f}" y2="{y}" stroke="{self.a if hot else self.ink}" stroke-width="6" stroke-linecap="round"/>')
            s.append(f'<circle cx="{bx + w:.0f}" cy="{y}" r="17" fill="{self.a if hot else self.ink}"/><circle cx="{bx + w:.0f}" cy="{y}" r="7" fill="{self.bg}"/>')
            s.append(_t(bx + w + 32, y + 11, f'{v:,}{unit}', 31, self.a if hot else self.ink, self.title_font, weight=900))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def compare(self, name, title, sub, cards, source, W=1200, H=760):   # 신문 단(세로줄로 나눈 칸)
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(cards)
        cw = (W - 128) / n
        avail = H - top - 100
        ch = min(avail, 270 + 44 * max(len(c[2]) for c in cards))
        top += (avail - ch) / 2 - 20
        for i, (big, head, lines, c) in enumerate(cards):
            c = c or (self.a if i == 0 else self.ink)
            x = 64 + i * cw
            if i:
                s.append(f'<line x1="{x:.0f}" y1="{top + 20}" x2="{x:.0f}" y2="{top + 20 + ch:.0f}" stroke="{self.ink}" stroke-width="1.5"/>')
            px = x + (36 if i else 8)
            s.append(_t(px, top + 110, big, _fit(big, cw - 60, 76, 34), c, self.title_font, weight=900))
            s.append(_t(px, top + 166, head, _fit(head, cw - 60, 32, 20), self.ink, self.title_font, weight=700))
            s.append(f'<rect x="{px:.0f}" y="{top + 186}" width="60" height="4" fill="{c}"/>')
            for k, ln in enumerate(lines):
                s.append(_t(px, top + 236 + k * 44, ln, _fit(ln, cw - 70, 26, 17), self.soft, self.body_font, weight=400))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def thumbnail(self, slug, lines, track, note='', art=None):
        W, H = 1200, 900
        art = _scene_name(art, lines)
        s = self._svg(W, H, fig=False)
        s.append(f'<rect x="56" y="56" width="{W - 112}" height="{H - 112}" fill="none" stroke="{self.ink}" stroke-width="5"/>'
                 f'<rect x="70" y="70" width="{W - 140}" height="{H - 140}" fill="none" stroke="{self.ink}" stroke-width="1.5"/>')
        s.append(_t(W / 2, 140, _track(track) + ' · ' + BRAND, 28, self.soft, self.body_font, 'middle', 500, 'letter-spacing="2"'))
        s.append(f'<rect x="120" y="168" width="{W - 240}" height="3" fill="{self.ink}"/><rect x="120" y="176" width="{W - 240}" height="1" fill="{self.ink}"/>')
        if art:
            end = self._title_block(s, 120, 330, lines, 520, mark=False, colors=(self.ink, self.a), smax=96, weight=900)
            s.append(f'<rect x="690" y="222" width="400" height="420" fill="{self.bg}" stroke="{self.ink}" stroke-width="3"/>')
            s.append(_sa.scene(art, 690, 222, 1.0, pen=self.pen, accent=self.a, seed=art))
            s.append(f'<rect x="690" y="222" width="400" height="420" fill="#f4e9d0" opacity=".14"/>')   # 종이 톤
            s.append(_t(890, 676, '그림 · ' + _track(track), 20, self.soft, self.body_font, 'middle', 400, 'font-style="italic"'))
            if note:
                s.append(f'<rect x="120" y="{min(end, 640):.0f}" width="60" height="5" fill="{self.a}"/>')
                s.append(_t(120, min(end, 640) + 56, note, _fit(note, 520, 38, 22), self.ink, self.body_font, weight=500))
        else:
            end = self._title_block(s, W / 2, 360, lines, W - 300, 'middle', mark=False, colors=(self.ink, self.a), smax=116, weight=900)
            if note:
                s.append(f'<rect x="{W / 2 - 40:.0f}" y="{H - 250}" width="80" height="5" fill="{self.a}"/>')
                s.append(_t(W / 2, H - 170, note, _fit(note, W - 320, 42, 24), self.ink, self.body_font, 'middle', 500))
        s.append(f'<rect x="120" y="{H - 130}" width="{W - 240}" height="1.5" fill="{self.ink}"/>')
        s.append('</svg>')
        return self._out(THUMB / f'{slug}.svg', s)


class Blueprint(Skin):
    """어두운 모눈 바탕 + 흰 선 도면 느낌, 막대는 테두리만 + 빗금."""
    name = 'blueprint'
    title_font, body_font = 'Do Hyeon', SANS
    tw = 400
    card_line, card_dash, shadow = '#ffffff', '10 6', False

    def __init__(self, accent='#1f6feb'):
        super().__init__(accent)
        self.bg, self.ink, self.soft, self.grid = _dark(accent, .32), '#ffffff', _tint(accent, .55), _dark(accent, .5)
        self.panel, self.card_bg = self.bg, _dark(accent, .38)
        self.hi = _tint(accent, .45)

    def _svg(self, W, H, fig=True):
        s = super()._svg(W, H, fig)
        s.append('<defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse">'
                 f'<path d="M40 0H0V40" fill="none" stroke="{self.grid}" stroke-width="1.2"/></pattern>'
                 '<pattern id="g2" width="200" height="200" patternUnits="userSpaceOnUse">'
                 f'<path d="M200 0H0V200" fill="none" stroke="{_dark(self.a, .62)}" stroke-width="2.4"/></pattern>'
                 '<pattern id="h" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                 f'<rect width="5" height="14" fill="{_tint(self.a, .35)}"/></pattern>'
                 f'<radialGradient id="vg" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs>')
        s.append(f'<rect width="{W}" height="{H}" fill="url(#g)"/><rect width="{W}" height="{H}" fill="url(#g2)"/>')
        s.append(f'<rect width="{W}" height="{H}" fill="url(#vg)"/>')
        for cx, cy in ((26, 26), (W - 26, 26), (26, H - 26), (W - 26, H - 26)):   # 도면 모서리 표시
            s.append(f'<path d="M{cx - 12} {cy} h24 M{cx} {cy - 12} v24" stroke="{self.soft}" stroke-width="2"/>')
        return s

    def _head(self, s, W, title, sub):
        size = _fit(title, W - 200, 48, 30)
        s.append(f'<rect x="56" y="50" width="{_w(title, size) + 44:.0f}" height="74" fill="{_dark(self.a, .25)}" stroke="#ffffff" stroke-width="3"/>')
        s.append(f'<rect x="50" y="44" width="12" height="12" fill="{self.hi}"/>')
        s.append(_t(78, 103, title, size, '#ffffff', self.title_font, weight=400))
        s.append(_t(58, 162, sub, _fit(sub, W - 128, 27, 18), self.soft, self.body_font, weight=400))
        return 210

    def _foot(self, s, W, H, source):
        s.append(f'<path d="M64 {H - 66} H{W - 64}" stroke="{self.soft}" stroke-width="1.5" stroke-dasharray="6 6"/>')
        s.append(_t(64, H - 30, source, _fit(source, W - 420, 21, 15), self.soft, self.body_font, weight=400))
        s.append(_t(W - 64, H - 30, BRAND, 21, self.soft, self.body_font, 'end', 400))
        s.append('</svg>')

    def bars(self, name, title, sub, items, source, unit='', W=1200, H=760):   # 세로 막대(테두리+빗금)
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        base = H - 160
        vmax = max(v for _, v, _ in items) or 1
        n = len(items)
        bw = min(170, (W - 200) // n - 60)
        gap = (W - 120 - n * bw) / (n + 1)
        for k in (1, 2, 3):
            gy = base - (base - top - 80) * k / 4
            s.append(f'<line x1="60" y1="{gy:.0f}" x2="{W - 60}" y2="{gy:.0f}" stroke="{self.soft}" stroke-width="1" stroke-dasharray="3 7" opacity=".7"/>')
        s.append(f'<line x1="60" y1="{base}" x2="{W - 60}" y2="{base}" stroke="#ffffff" stroke-width="3"/>')
        for i, (lab, v, small) in enumerate(items):
            x = 60 + gap * (i + 1) + bw * i
            h = max((base - top - 80) * v / vmax, 8)
            hot = v == vmax
            s.append(f'<rect x="{x:.0f}" y="{base - h:.0f}" width="{bw}" height="{h:.0f}" fill="{_dark(self.a, .45)}"/>')
            s.append(f'<rect x="{x:.0f}" y="{base - h:.0f}" width="{bw}" height="{h:.0f}" fill="url(#h)" stroke="{self.hi if hot else "#ffffff"}" stroke-width="{4 if hot else 3}"/>')
            s.append(f'<path d="M{x:.0f} {base - h - 8:.0f} h{bw}" stroke="{self.soft}" stroke-width="1.5"/>'
                     f'<path d="M{x:.0f} {base - h - 14:.0f} v12 M{x + bw:.0f} {base - h - 14:.0f} v12" stroke="{self.soft}" stroke-width="1.5"/>')
            val = f'{v:,}{unit}'
            s.append(_t(x + bw / 2, base - h - 24, val, _fit(val, bw + gap * .8, 36, 20), self.hi if hot else '#ffffff', self.title_font, 'middle', 400))
            s.append(_t(x + bw / 2, base + 44, lab, _fit(lab, bw + gap * .8, 28, 18), '#ffffff', self.body_font, 'middle', 700))
            if small:
                s.append(_t(x + bw / 2, base + 76, small, _fit(small, bw + gap * .8, 21, 14), self.soft, self.body_font, 'middle', 400))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def compare(self, name, title, sub, cards, source, W=1200, H=760):
        s = self._svg(W, H)
        top = self._head(s, W, title, sub)
        n = len(cards)
        cw = (W - 128 - (n - 1) * 28) / n
        avail = H - top - 100
        ch = min(avail, 290 + 42 * max(len(c[2]) for c in cards))
        top += (avail - ch) / 2 - 20
        for i, (big, head, lines, c) in enumerate(cards):
            x = 64 + i * (cw + 28)
            s.append(self._card(x, top + 20, cw, ch, 6))
            s.append(_t(x + 16, top + 48, f'NO.{i + 1:02d}', 18, self.soft, SANS, weight=700, extra='letter-spacing="2"'))
            s.append(_t(x + cw / 2, top + 130, big, _fit(big, cw - 60, 70, 34), self.hi, self.title_font, 'middle', 400))
            s.append(_t(x + cw / 2, top + 188, head, _fit(head, cw - 60, 34, 20), '#ffffff', self.title_font, 'middle', 400))
            s.append(f'<path d="M{x + 40:.0f} {top + 212} h{cw - 80:.0f}" stroke="{self.soft}" stroke-width="1.5" stroke-dasharray="4 6"/>')
            for k, ln in enumerate(lines):
                s.append(_t(x + cw / 2, top + 256 + k * 42, ln, _fit(ln, cw - 60, 26, 16), self.soft, self.body_font, 'middle', 500))
        self._foot(s, W, H, source)
        return self._out(FIG / f'{name}.svg', s)

    def _hot_fill(self):
        return _dark(self.a, .5)

    def _hot_ink(self):
        return self.hi

    def _badge(self, s, x, y, text, fill, ink='#ffffff', size=22, anchor='start'):
        super()._badge(s, x, y, text, self.hi if fill == self.a else fill, _dark(self.a, .25) if fill == self.a else ink, size, anchor)

    def thumbnail(self, slug, lines, track, note='', art=None):
        W, H = 1200, 900
        art = _scene_name(art, lines)
        s = self._svg(W, H, fig=False)
        s.append(_t(80, 140, '[ ' + _track(track) + ' ]', 34, self.soft, self.body_font, weight=700, extra='letter-spacing="3"'))
        s.append(_t(W - 80, 140, BRAND, 28, self.soft, self.body_font, 'end', 500))
        s.append(f'<path d="M80 170 H{W - 80}" stroke="{self.soft}" stroke-width="1.5" stroke-dasharray="6 6"/>')
        colors = ('#ffffff', self.hi, self.hi)
        if art:
            s.append(f'<rect x="680" y="222" width="440" height="462" fill="{_dark(self.a, .25)}" stroke="#ffffff" stroke-width="3" stroke-dasharray="12 8"/>')
            s.append(_sa.scene(art, 700, 242, 1.0, pen=self.pen, accent=self.a, seed=art))
            s.append(f'<path d="M680 712 h440 M680 702 v20 M1120 702 v20" stroke="{self.soft}" stroke-width="2"/>')
            s.append(_t(900, 748, 'FIG. 01', 20, self.soft, SANS, 'middle', 700, 'letter-spacing="3"'))
            end = self._title_block(s, 80, 320, lines, 560, mark=False, colors=colors, smax=104, weight=400)
        else:
            s.append(f'<circle cx="980" cy="640" r="230" fill="none" stroke="#ffffff" stroke-width="4" stroke-dasharray="14 10"/>'
                     f'<circle cx="980" cy="640" r="150" fill="none" stroke="{self.soft}" stroke-width="2"/>'
                     f'<path d="M980 380 V900 M720 640 H1200" stroke="{self.soft}" stroke-width="1.5"/>')
            end = self._title_block(s, 80, 330, lines, W - 160, mark=False, colors=colors, smax=120, weight=400)
        if note:
            y0 = max(end + 20, H - 150)
            s.append(_t(84, min(y0, H - 90), '— ' + note, _fit('— ' + note, 560 if art else 800, 40, 22), self.soft, self.body_font, weight=400))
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

    def thumbnail(self, slug, lines, track, note='', art=None):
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
    for n, acc in (('clean', '#1f6feb'), ('card', '#e0662f'), ('editorial', '#1e8a5a'), ('blueprint', '#7b4bc4')):
        sk = skin(n, acc)
        sk.thumbnail(f'{n}-thumb', ['연말정산 환급', '언제 들어와?'], 'life', '3월 18일 일정')
        sk.thumbnail(f'{n}-thumb-art', ['연말정산 환급', '언제 들어와?'], 'life', '3월 18일 일정', art=True)
        sk.bars(f'{n}-bars', '월세별 세액공제', '총급여 5,500만원 이하, 17%', [('월 40만원', 816000, '1년 480만원'), ('월 60만원', 1224000, '1년 720만원'),
                ('월 80만원', 1632000, '1년 960만원'), ('월 100만원', 1700000, '1,000만원 한도')], '자료: 국세청 안내(2026년 11월 기준)', '원')
        sk.compare(f'{n}-compare', '공제율 두 가지', '총급여에 따라 달라요', [('17%', '5,500만원 이하', ['최대 170만원', '종합소득 4,500만원 이하'], None),
                   ('15%', '8,000만원 이하', ['최대 150만원', '종합소득 7,000만원 이하'], None)], '자료: 국세청')
        sk.steps(f'{n}-steps', '신청 순서', '회사 연말정산 기준', [('서류 준비', '임대차계약서·이체 내역', False), ('간소화 확인', '홈택스에서 월세 반영 여부', False),
                 ('회사 제출', '1월 중 제출', True)], '자료: 국세청')
    print(out)
