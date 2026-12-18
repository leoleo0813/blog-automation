"""일러스트 부품(사람·캐릭터·건물·배경·물건) — 2026-12-18 사용자 요청
"만들어진 이미지가 글 위주잖아? 사람, 캐릭터, 건물, 배경 등 그림 이미지도 적절하게 섞어줘" → 같은 날 "퀄리티를 조금 더 업그레이드".

v2: 모든 물체에 밝은 면/그림자 면(2톤 음영), 얼굴(눈썹·눈 반짝임·코·귀·볼), 머리 결 하이라이트, 옷 깃·소매·주름,
건물 옆면(입체)·창틀·유리 반사·문 손잡이·간판, 배경 그라데이션 하늘·먼/가까운 건물 층·덤불·새, 바닥 그림자.

    from blog_automation import scene_art as sa
    svg_part = sa.scene('tax', x=700, y=180, s=1.2, pen='flat', accent='#1f6feb')
    sa.topic_scene('연말정산 환급')   # 키워드 → 장면 이름

pen='flat'(티스토리: 테두리 없는 음영 그림) / 'line'(네이버: 진한 펜 선 + 옅은 색).
"""
import random

SKIN = ['#f9d7bd', '#f2c4a0', '#e3ae87', '#c9906a']
HAIR = ['#2b2118', '#3b2a1a', '#5a3a22', '#1d1d1d', '#8a5a2b', '#bfbfbf']
INK = '#2a2d33'
_uid = [0]


def _id(prefix):
    _uid[0] += 1
    return f'{prefix}{_uid[0]}'


def _rgb(c):
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def dark(c, k=.18):
    return '#%02x%02x%02x' % tuple(int(v * (1 - k)) for v in _rgb(c))


def light(c, k=.25):
    return '#%02x%02x%02x' % tuple(int(v + (255 - v) * k) for v in _rgb(c))


def _soft(c):
    return light(c, .32) if c.startswith('#') and len(c) == 7 else c


class Pen:
    def __init__(self, pen='flat', accent='#1f6feb'):
        self.line = pen == 'line'
        self.a = accent

    def st(self, fill, w=3):
        if self.line:
            return f'fill="{_soft(fill)}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
        return f'fill="{fill}"'

    def shade(self, d, fill, op=1):
        """그림자 면(같은 색 어둡게). 선 그림에서는 옅게."""
        return f'<path d="{d}" fill="{dark(fill, .16 if not self.line else .08)}" opacity="{op}"/>'

    def hi(self, d, op=.35):
        return f'<path d="{d}" fill="#ffffff" opacity="{op}"/>'


def _g(x, y, s, body):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.3f})">{body}</g>'


# ---------------------------------------------------------------- 사람
def person(p, x=0, y=0, s=1.0, age='adult', mood='happy', pose='stand', skin=0, hair=0, hair_style='short',
           top='#4c7bd9', bottom='#3b4250', prop='', flip=False):
    """키 약 300(발끝 y=300). age adult/senior/youth/child, mood happy/worry/think/surprise,
    pose stand/point/wave/hold, hair_style short/long/bun/bald/cap, prop glasses/tie/coat/backpack/cane/apron"""
    sk = SKIN[skin % len(SKIN)]
    hc = HAIR[-1] if age == 'senior' else HAIR[hair % len(HAIR)]
    k = .72 if age == 'child' else 1.0
    coat = prop == 'coat'
    cloth = '#ffffff' if coat else top
    o = ['<ellipse cx="0" cy="298" rx="70" ry="9" fill="#000" opacity=".13"/>']
    # 다리(바지 주름) + 신발(하이라이트)
    for lx in (-33, 5):
        o.append(f'<path d="M{lx} 196 h28 v92 q0 6 -6 6 h-16 q-6 0 -6 -6 z" {p.st(bottom)}/>')
        o.append(p.shade(f'M{lx + 18} 196 h10 v92 q0 6 -6 6 h-4 z', bottom))
        o.append(f'<path d="M{lx - 8} 288 q0 -10 14 -10 h22 q14 0 16 12 v4 h-52 z" {p.st("#2b2f36")}/>')
        o.append(f'<path d="M{lx - 2} 284 h14" stroke="#fff" stroke-width="3" opacity=".35" stroke-linecap="round"/>')
    # 몸통(어깨 둥글게) + 한쪽 그림자 + 깃
    torso = 'M-60 206 Q-64 116 -38 100 Q-20 92 0 92 Q20 92 38 100 Q64 116 60 206 Z'
    o.append(f'<path d="{torso}" {p.st(cloth)}/>')
    o.append(p.shade('M20 94 Q38 100 50 112 Q64 130 60 206 L24 206 Q30 150 20 94 Z', cloth, .9))
    o.append(f'<path d="M-60 196 h120 v10 h-120 z" fill="{dark(cloth, .22)}" opacity=".5"/>')   # 허리 밑단
    if coat:
        o.append(f'<path d="M-14 96 L-4 206 M14 96 L4 206" stroke="{dark("#ffffff", .2)}" stroke-width="3"/>')
        o.append(f'<path d="M-16 98 L0 128 L16 98 Z" {p.st(top)}/>')
        o.append(f'<rect x="20" y="136" width="20" height="16" rx="3" fill="{p.a}" opacity=".8"/>')   # 명찰
        o.append(f'<path d="M-30 110 q-8 40 6 56 q14 10 20 -6" fill="none" stroke="#868e96" stroke-width="4"/><circle cx="-4" cy="160" r="7" fill="#868e96"/>')   # 청진기
    else:
        o.append(f'<path d="M-18 94 L0 116 L18 94" fill="none" stroke="{dark(cloth, .3)}" stroke-width="4" stroke-linejoin="round"/>')
    if prop == 'tie':
        o.append(f'<path d="M-18 94 L0 116 L18 94 L14 92 L0 106 L-14 92 Z" fill="#ffffff"/>')
        o.append(f'<path d="M0 106 l-8 10 l8 54 l8 -54 z" {p.st("#c92a2a")}/><path d="M0 116 l4 50 l4 -50 z" fill="#a51d1d" opacity=".6"/>')
    if prop == 'apron':
        o.append(f'<path d="M-36 128 h72 v74 h-72 z" {p.st("#ffffff")}/><path d="M-36 128 l-6 -26 M36 128 l6 -26" stroke="#dee2e6" stroke-width="5"/>')
    if prop == 'backpack':
        o.append(f'<path d="M-36 100 q-6 30 -4 70" fill="none" stroke="{dark(p.a, .3)}" stroke-width="9" stroke-linecap="round"/>')
    # 팔(소매 끝단 + 손)
    def arm(side, ang):
        cx = side * 50
        return (f'<g transform="rotate({ang} {cx} 108)">'
                f'<path d="M{cx - 13} 104 q13 -8 26 0 v74 q-13 6 -26 0 z" {p.st(cloth)}/>'
                f'<path d="M{cx + (2 if side > 0 else -13)} 104 q6 0 11 3 v71 q-5 2 -11 2 z" fill="{dark(cloth, .16)}" opacity=".8"/>'
                f'<rect x="{cx - 14}" y="172" width="28" height="9" rx="4" fill="{dark(cloth, .25)}"/>'
                f'<ellipse cx="{cx}" cy="194" rx="13" ry="15" {p.st(sk)}/>'
                f'<path d="M{cx - 6} 186 q6 -4 12 0" stroke="{dark(sk, .2)}" stroke-width="2" fill="none"/></g>')
    la = {'stand': 8, 'point': 8, 'wave': 8, 'hold': -32}[pose]
    ra = {'stand': -8, 'point': -108, 'wave': -152, 'hold': 32}[pose]
    o.append(arm(-1, la))
    o.append(arm(1, ra))
    if prop == 'cane':
        o.append(f'<path d="M76 176 v118 M76 176 q0 -18 -18 -18" fill="none" stroke="#7a4e2d" stroke-width="8" stroke-linecap="round"/>')
    # 목(그림자) · 귀 · 머리
    o.append(f'<rect x="-12" y="76" width="24" height="24" {p.st(sk)}/><rect x="-12" y="76" width="24" height="9" fill="{dark(sk, .18)}"/>')
    o.append(f'<ellipse cx="-46" cy="48" rx="9" ry="12" {p.st(sk)}/><ellipse cx="46" cy="48" rx="9" ry="12" {p.st(sk)}/>')
    o.append(f'<ellipse cx="0" cy="44" rx="45" ry="47" {p.st(sk)}/>')
    o.append(p.shade('M24 4 Q46 18 45 46 Q44 76 18 90 Q36 60 24 4 Z', sk, .55))
    # 머리 모양(결 + 하이라이트)
    if hair_style == 'long':
        o.append(f'<path d="M-50 44 Q-56 -14 0 -10 Q56 -14 50 44 L52 104 Q36 92 34 52 Q20 24 -6 22 Q-28 30 -34 52 Q-36 92 -52 104 Z" {p.st(hc)}/>')
    elif hair_style == 'bun':
        o.append(f'<circle cx="0" cy="-16" r="19" {p.st(hc)}/><path d="M-48 40 Q-50 -12 0 -10 Q50 -12 48 40 Q32 14 0 14 Q-32 14 -48 40 Z" {p.st(hc)}/>')
    elif hair_style == 'cap':
        o.append(f'<path d="M-48 32 Q-46 -14 0 -12 Q46 -14 48 32 Z" {p.st(p.a)}/><path d="M6 26 h56 q8 2 0 10 h-56 z" {p.st(dark(p.a, .15))}/>'
                 f'<circle cx="0" cy="-10" r="5" fill="{dark(p.a, .3)}"/>')
    elif hair_style == 'bald':
        o.append(f'<path d="M-46 44 q-6 -18 8 -24 M46 44 q6 -18 -8 -24" stroke="{hc}" stroke-width="9" fill="none" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M-48 38 Q-52 -12 0 -8 Q52 -12 48 38 Q42 20 22 16 Q30 8 18 4 Q4 18 -20 14 Q-40 16 -48 38 Z" {p.st(hc)}/>')
    if hair_style not in ('bald', 'cap'):
        o.append(p.hi('M-30 4 Q-14 -6 6 -4 Q-10 2 -26 12 Z', .28))
    # 얼굴: 눈썹 · 눈(반짝임) · 코 · 입 · 볼
    brow = {'happy': ('M-26 26 q8 -6 16 0', 'M10 26 q8 -6 16 0'), 'worry': ('M-26 24 q8 4 16 -2', 'M10 22 q8 6 16 2'),
            'think': ('M-26 26 h16', 'M10 22 q8 -4 16 2'), 'surprise': ('M-26 20 q8 -8 16 0', 'M10 20 q8 -8 16 0')}[mood]
    o.append(''.join(f'<path d="{b}" stroke="{dark(hc, .1)}" stroke-width="4" fill="none" stroke-linecap="round"/>' for b in brow))
    if mood == 'surprise':
        o.append(f'<ellipse cx="-18" cy="42" rx="7" ry="8" fill="{INK}"/><ellipse cx="18" cy="42" rx="7" ry="8" fill="{INK}"/>')
    elif mood == 'happy' and pose in ('wave',):
        o.append(f'<path d="M-25 44 q7 -8 14 0 M11 44 q7 -8 14 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    else:
        o.append(f'<ellipse cx="-18" cy="43" rx="6" ry="7" fill="{INK}"/><ellipse cx="18" cy="43" rx="6" ry="7" fill="{INK}"/>')
    if not (mood == 'happy' and pose == 'wave'):
        o.append('<circle cx="-16" cy="40" r="2.4" fill="#fff"/><circle cx="20" cy="40" r="2.4" fill="#fff"/>')
    o.append(f'<path d="M0 50 q4 8 -2 10" stroke="{dark(sk, .25)}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    o.append({'happy': f'<path d="M-14 66 q14 14 28 0 q-14 4 -28 0 z" fill="#c0504d"/>',
              'worry': f'<path d="M-12 72 q12 -10 24 0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>',
              'think': f'<path d="M-8 70 q8 -3 16 0" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>',
              'surprise': f'<ellipse cx="0" cy="70" rx="8" ry="10" fill="#c0504d"/>'}[mood])
    o.append('<ellipse cx="-30" cy="60" rx="9" ry="6" fill="#ff8f9a" opacity=".45"/><ellipse cx="30" cy="60" rx="9" ry="6" fill="#ff8f9a" opacity=".45"/>')
    if mood == 'worry':
        o.append(f'<path d="M42 8 q9 15 0 22 q-9 -7 0 -22" fill="#74c0fc"/>')
    if mood == 'think':
        o.append(f'<circle cx="60" cy="-6" r="6" fill="#fff" stroke="#adb5bd" stroke-width="2"/><circle cx="78" cy="-26" r="11" fill="#fff" stroke="#adb5bd" stroke-width="2"/>')
    if age == 'senior':
        o.append(f'<path d="M-32 30 q6 -3 12 0 M20 30 q6 -3 12 0 M-36 56 q4 4 2 8 M36 56 q-4 4 -2 8" stroke="{dark(sk, .25)}" stroke-width="2" fill="none"/>')
    if prop == 'glasses' or age == 'senior':
        o.append(f'<rect x="-31" y="31" width="26" height="22" rx="8" fill="#fff" fill-opacity=".15" stroke="{INK}" stroke-width="3"/>'
                 f'<rect x="5" y="31" width="26" height="22" rx="8" fill="#fff" fill-opacity=".15" stroke="{INK}" stroke-width="3"/><path d="M-5 41 h10" stroke="{INK}" stroke-width="3"/>')
    body = ''.join(o)
    if flip:
        body = f'<g transform="scale(-1 1)">{body}</g>'
    return _g(x, y + 300 * s * (1 - k), s * k, body)


def mascot(p, x=0, y=0, s=1.0, color=None, mood='happy', say=''):
    """동글이 캐릭터(귀 달린 둥근 몸, 배 무늬, 손발). 바닥 y=200."""
    c = color or p.a
    o = ['<ellipse cx="0" cy="198" rx="74" ry="10" fill="#000" opacity=".13"/>',
         f'<path d="M-54 44 l-12 -50 l40 28 z M54 44 l12 -50 l-40 28 z" {p.st(c)}/>',
         f'<path d="M-50 22 l-6 -20 l16 12 z M50 22 l6 -20 l-16 12 z" fill="#ffb3c1"/>',
         f'<ellipse cx="-40" cy="190" rx="22" ry="12" {p.st(dark(c, .1))}/><ellipse cx="40" cy="190" rx="22" ry="12" {p.st(dark(c, .1))}/>',
         f'<ellipse cx="0" cy="110" rx="86" ry="90" {p.st(c)}/>',
         p.shade('M40 34 Q86 60 86 110 Q86 170 30 196 Q70 140 40 34 Z', c, .7),
         p.hi('M-60 60 Q-40 30 -10 26 Q-40 46 -50 80 Z', .3),
         f'<ellipse cx="0" cy="134" rx="52" ry="46" {p.st("#ffffff")}/>',
         f'<ellipse cx="-30" cy="88" rx="10" ry="12" fill="{INK}"/><ellipse cx="30" cy="88" rx="10" ry="12" fill="{INK}"/>',
         '<circle cx="-26" cy="83" r="4" fill="#fff"/><circle cx="34" cy="83" r="4" fill="#fff"/>',
         '<ellipse cx="-54" cy="108" rx="12" ry="8" fill="#ff8f9a" opacity=".6"/><ellipse cx="54" cy="108" rx="12" ry="8" fill="#ff8f9a" opacity=".6"/>',
         (f'<path d="M-14 112 q14 16 28 0 q-14 5 -28 0 z" fill="#c0504d"/>' if mood == 'happy' else f'<ellipse cx="0" cy="116" rx="8" ry="10" fill="#c0504d"/>'),
         f'<ellipse cx="-80" cy="128" rx="14" ry="20" transform="rotate(-20 -80 128)" {p.st(c)}/><ellipse cx="80" cy="120" rx="14" ry="20" transform="rotate(30 80 120)" {p.st(c)}/>']
    if say:
        w = 34 + sum(26 if ord(ch) > 127 else 15 for ch in say)
        o.append(f'<rect x="40" y="-44" width="{w}" height="56" rx="24" fill="#fff" stroke="{INK}" stroke-width="3"/><path d="M58 10 l-14 22 l28 -22" fill="#fff" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<text x="{40 + w / 2:.0f}" y="-6" font-family="Jua" font-size="26" text-anchor="middle" fill="{INK}">{say}</text>')
    return _g(x, y, s, ''.join(o))


# ---------------------------------------------------------------- 건물(앞면 + 옆면 입체)
def _windows(p, x0, y0, cols, rows, w, h, gx, gy, lit=0):
    o = []
    for r in range(rows):
        for c in range(cols):
            wx, wy = x0 + c * gx, y0 + r * gy
            glass = '#ffe8a3' if (r * cols + c) % 5 == lit else '#bfe0ff'
            o.append(f'<rect x="{wx}" y="{wy}" width="{w}" height="{h}" rx="3" {p.st(glass, 2)}/>')
            o.append(f'<path d="M{wx + 3} {wy + h - 4} L{wx + w * .55} {wy + 3} h{w * .22} L{wx + 7} {wy + h - 4} Z" fill="#fff" opacity=".45"/>')
            o.append(f'<rect x="{wx - 2}" y="{wy + h}" width="{w + 4}" height="4" fill="#ffffff" opacity=".7"/>')
    return ''.join(o)


def _box3d(p, x, y, w, h, front, depth=26):
    """앞면 + 오른쪽 옆면 + 지붕 윗면"""
    return (f'<path d="M{x + w} {y} l{depth} {-depth * .5} v{h} l{-depth} {depth * .5} z" {p.st(dark(front, .2))}/>'
            f'<path d="M{x} {y} l{depth} {-depth * .5} h{w} l{-depth} {depth * .5} z" {p.st(light(front, .25))}/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {p.st(front)}/>')


def building(p, kind='house', x=0, y=0, s=1.0):
    """바닥 y=300, 너비 약 260."""
    a = p.a
    o = []
    door = lambda dx, dy, dw=48, dh=80, c='#8a5a2b': (f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="4" {p.st(c)}/>'
                                                       f'<rect x="{dx + 6}" y="{dy + 8}" width="{dw - 12}" height="{dh * .4:.0f}" rx="3" fill="#bfe0ff" opacity=".8"/>'
                                                       f'<circle cx="{dx + dw - 10}" cy="{dy + dh * .6:.0f}" r="4" fill="#ffd43b"/>')
    if kind == 'house':
        o += [_box3d(p, -110, 140, 220, 160, '#fff1dc'), f'<path d="M-132 150 L0 44 L132 150 Z" {p.st("#e8590c")}/>',
              f'<path d="M0 44 L132 150 L152 140 L22 34 Z" {p.st(dark("#e8590c", .2))}/>',
              ''.join(f'<path d="M{-120 + i * 26} {150 - (i if i < 5 else 10 - i) * 0} h24" stroke="{dark("#e8590c", .25)}" stroke-width="2"/>' for i in range(10)),
              f'<rect x="56" y="62" width="26" height="54" {p.st("#9aa5b1")}/>', door(-24, 220), _windows(p, -92, 178, 1, 1, 46, 42, 0, 0, 1),
              _windows(p, 46, 178, 1, 1, 46, 42, 0, 0, 0), f'<ellipse cx="-120" cy="296" rx="30" ry="16" fill="#69db7c"/>']
    elif kind == 'apartment':
        o += [_box3d(p, -120, 20, 140, 280, '#e9ecef'), _windows(p, -106, 40, 3, 5, 30, 30, 44, 48, 3),
              _box3d(p, 34, 84, 96, 216, '#dee2e6', 20), _windows(p, 46, 102, 2, 4, 28, 28, 42, 48, 2),
              f'<rect x="-78" y="248" width="56" height="52" rx="4" {p.st("#adb5bd")}/><rect x="-70" y="256" width="40" height="44" fill="#bfe0ff"/>',
              f'<rect x="-120" y="14" width="140" height="10" fill="{a}"/>']
    elif kind in ('bank', 'government'):
        roof = a if kind == 'bank' else '#495057'
        o += [f'<rect x="-136" y="272" width="272" height="28" {p.st("#ced4da")}/>', f'<rect x="-124" y="262" width="248" height="12" {p.st("#dee2e6")}/>',
              f'<path d="M-142 112 L0 30 L142 112 Z" {p.st(roof)}/>', f'<path d="M-110 104 L0 44 L110 104 Z" fill="{light(roof, .2)}"/>',
              f'<rect x="-130" y="112" width="260" height="22" {p.st(dark("#e9ecef", .1))}/>']
        for i in range(5):
            cx = -108 + i * 54
            o.append(f'<rect x="{cx}" y="134" width="28" height="128" {p.st("#f8f9fa")}/><rect x="{cx + 18}" y="134" width="10" height="128" fill="#dee2e6"/>'
                     f'<rect x="{cx - 4}" y="134" width="36" height="8" fill="#e9ecef"/>')
        o.append(f'<circle cx="0" cy="80" r="20" fill="#fff"/><text x="0" y="92" font-family="Jua" font-size="30" text-anchor="middle" fill="{roof}">{"₩" if kind == "bank" else "★"}</text>')
        o.append(f'<path d="M140 40 v80" stroke="#868e96" stroke-width="4"/><path d="M140 40 h36 v22 h-36 z" fill="{a}"/>' if kind == 'government' else '')
    elif kind == 'hospital':
        o += [_box3d(p, -120, 70, 240, 230, '#ffffff'), _box3d(p, -40, 24, 80, 50, '#f8f9fa', 16),
              f'<path d="M-12 30 h24 v12 h12 v24 h-12 v12 h-24 v-12 h-12 v-24 h12 z" fill="#e03131"/>',
              _windows(p, -102, 110, 4, 2, 34, 32, 56, 56, 6), door(-30, 224, 60, 76, '#a5d8ff'),
              f'<rect x="-120" y="190" width="240" height="8" fill="#e03131" opacity=".8"/>']
    elif kind == 'school':
        o += [_box3d(p, -130, 120, 260, 180, '#ffe8cc'), _box3d(p, -36, 60, 72, 64, '#ffd8a8', 16),
              f'<path d="M-46 64 L0 18 L46 64 Z" {p.st("#c92a2a")}/>', f'<circle cx="0" cy="92" r="17" {p.st("#fff")}/><path d="M0 82 v10 h8" stroke="{INK}" stroke-width="3" fill="none"/>',
              door(-22, 236, 44, 64), _windows(p, -114, 158, 2, 1, 36, 34, 56, 0, 0), _windows(p, 50, 158, 2, 1, 36, 34, 40, 0, 1),
              f'<path d="M-150 300 v-40 M-150 260 h24 v14 h-24" stroke="#868e96" stroke-width="4" fill="#ffd43b"/>']
    elif kind == 'office':
        o += [_box3d(p, -90, 0, 180, 300, '#5c7cfa', 30)]
        o += [f'<rect x="{-74 + c * 50}" y="{18 + r * 40}" width="38" height="28" {p.st("#dbe4ff", 2)}/>'
              f'<path d="M{-70 + c * 50} {42 + r * 40} L{-50 + c * 50} {20 + r * 40}" stroke="#fff" stroke-width="5" opacity=".5"/>' for r in range(6) for c in range(3)]
        o += [f'<rect x="-34" y="250" width="68" height="50" {p.st("#364fc7")}/><path d="M0 250 v50" stroke="#dbe4ff" stroke-width="3"/>']
    elif kind == 'store':
        o += [_box3d(p, -120, 110, 240, 190, '#fff9db'),
              ''.join(f'<path d="M{-124 + i * 41} 104 h41 v34 a20.5 20.5 0 0 1 -41 0 z" {p.st(a if i % 2 else "#ffffff")}/>' for i in range(6)),
              f'<rect x="-100" y="176" width="124" height="96" rx="4" {p.st("#bfe0ff", 2)}/><path d="M-92 266 L-40 184 h20 L-72 266 Z" fill="#fff" opacity=".5"/>',
              door(40, 186, 56, 114), f'<rect x="-60" y="74" width="120" height="28" rx="6" {p.st("#ffffff")}/>'
              f'<text x="0" y="96" font-family="Jua" font-size="22" text-anchor="middle" fill="{a}">OPEN</text>']
    return _g(x, y, s, ''.join(o))


# ---------------------------------------------------------------- 물건(하이라이트·그림자)
def thing(p, kind, x=0, y=0, s=1.0):
    a = p.a
    sh = '<ellipse cx="0" cy="66" rx="58" ry="8" fill="#000" opacity=".12"/>'
    o = {
        'phone': f'<rect x="-40" y="-70" width="80" height="140" rx="14" {p.st(INK)}/><rect x="-32" y="-58" width="64" height="108" rx="5" fill="#e7f5ff"/>'
                 f'<rect x="-24" y="-46" width="48" height="12" rx="4" fill="{a}"/><rect x="-24" y="-26" width="34" height="8" rx="3" fill="#adb5bd"/>'
                 f'<rect x="-24" y="-12" width="40" height="8" rx="3" fill="#ced4da"/><path d="M-30 -56 L10 -56 L-30 20 Z" fill="#fff" opacity=".35"/>',
        'doc': f'<path d="M-40 -56 h64 l24 24 v96 h-88 z" fill="#000" opacity=".1" transform="translate(8 6)"/><path d="M-44 -60 h64 l24 24 v96 h-88 z" {p.st("#ffffff")}/>'
               f'<path d="M20 -60 v24 h24 z" fill="#dee2e6"/><path d="M-28 -24 h50 M-28 -6 h56 M-28 12 h40" stroke="#adb5bd" stroke-width="6" stroke-linecap="round"/>'
               f'<circle cx="24" cy="38" r="15" fill="none" stroke="#e03131" stroke-width="4"/><path d="M18 38 l5 5 l9 -10" stroke="#e03131" stroke-width="4" fill="none"/>',
        'card': f'<rect x="-56" y="-34" width="120" height="76" rx="10" fill="#000" opacity=".1"/><rect x="-60" y="-38" width="120" height="76" rx="10" {p.st(a)}/>'
                f'<rect x="-60" y="-22" width="120" height="14" fill="{dark(a, .4)}"/><rect x="-44" y="6" width="26" height="18" rx="3" fill="#ffd43b"/>'
                f'<path d="M-60 -38 h60 l-30 76 h-30 z" fill="#fff" opacity=".18"/>',
        'coin': sh + f'<ellipse cx="-14" cy="18" rx="40" ry="38" {p.st("#f59f00")}/><ellipse cx="-14" cy="12" rx="40" ry="38" {p.st("#ffd43b")}/>'
                f'<ellipse cx="22" cy="-6" rx="40" ry="38" {p.st("#f59f00")}/><ellipse cx="22" cy="-12" rx="40" ry="38" {p.st("#fcc419")}/>'
                f'<text x="22" y="2" font-family="Jua" font-size="40" text-anchor="middle" fill="#e67700">₩</text><path d="M0 -36 q10 -10 24 -10" stroke="#fff" stroke-width="5" opacity=".6" fill="none"/>',
        'calendar': f'<rect x="-52" y="-46" width="112" height="104" rx="10" fill="#000" opacity=".1"/><rect x="-56" y="-50" width="112" height="104" rx="10" {p.st("#ffffff")}/>'
                    f'<path d="M-56 -40 a10 10 0 0 1 10 -10 h92 a10 10 0 0 1 10 10 v18 h-112 z" {p.st(a)}/>'
                    f'<rect x="-34" y="-60" width="8" height="20" rx="4" fill="{INK}"/><rect x="26" y="-60" width="8" height="20" rx="4" fill="{INK}"/>'
                    + ''.join(f'<rect x="{-42 + c * 22}" y="{-10 + r * 20}" width="14" height="12" rx="2" fill="{"#e03131" if (r, c) == (1, 2) else "#dee2e6"}"/>' for r in range(3) for c in range(4)),
        'piggy': sh + f'<ellipse cx="0" cy="8" rx="60" ry="48" {p.st("#ffc9c9")}/>' + p.shade('M20 -36 Q60 -20 60 8 Q60 46 10 56 Q50 20 20 -36 Z', '#ffc9c9', .6)
                 + f'<ellipse cx="54" cy="2" rx="16" ry="14" {p.st("#ffa8a8")}/><circle cx="50" cy="0" r="3" fill="{INK}"/><circle cx="58" cy="0" r="3" fill="{INK}"/>'
                 f'<path d="M-30 -36 l8 -20 l14 18" {p.st("#ffb3b3")}/><rect x="-14" y="-46" width="30" height="7" rx="3.5" fill="{INK}"/><circle cx="26" cy="-10" r="5" fill="{INK}"/>'
                 f'<rect x="-36" y="46" width="14" height="14" rx="4" fill="#ffa8a8"/><rect x="22" y="46" width="14" height="14" rx="4" fill="#ffa8a8"/>'
                 + p.hi('M-40 -20 Q-20 -40 6 -40 Q-20 -28 -34 -6 Z', .4),
        'chart': f'<rect x="-60" y="-52" width="128" height="104" rx="8" fill="#000" opacity=".1"/><rect x="-64" y="-56" width="128" height="104" rx="8" {p.st("#ffffff")}/>'
                 f'<path d="M-50 -30 h100 M-50 -6 h100 M-50 18 h100" stroke="#f1f3f5" stroke-width="3"/>'
                 f'<path d="M-48 30 L-18 0 L8 14 L44 -34" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M30 -36 l14 2 l-2 14" stroke="{a}" stroke-width="7" stroke-linecap="round" fill="none"/>'
                 + ''.join(f'<rect x="{-46 + i * 26}" y="{40 - h}" width="14" height="{h}" fill="{light(a, .5)}"/>' for i, h in enumerate((10, 16, 12, 22))),
        'magnifier': f'<circle cx="-10" cy="-10" r="38" {p.st("#e7f5ff")}/><circle cx="-10" cy="-10" r="38" fill="none" stroke="{INK}" stroke-width="9"/>'
                     f'<path d="M-30 -24 q10 -14 24 -14" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M18 18 L52 52" stroke="#7a4e2d" stroke-width="15" stroke-linecap="round"/>',
        'laptop': sh + f'<rect x="-60" y="-52" width="120" height="80" rx="8" {p.st("#343a40")}/><rect x="-52" y="-44" width="104" height="64" fill="#d0ebff"/>'
                  f'<rect x="-44" y="-36" width="50" height="8" rx="3" fill="{a}"/><rect x="-44" y="-22" width="70" height="6" rx="3" fill="#a5d8ff"/>'
                  f'<path d="M-50 -42 L0 -42 L-50 10 Z" fill="#fff" opacity=".3"/><path d="M-78 28 h156 l-10 16 h-136 z" {p.st("#adb5bd")}/><rect x="-14" y="30" width="28" height="4" rx="2" fill="#868e96"/>',
        'pill': f'<g transform="rotate(-20)"><rect x="-50" y="-20" width="100" height="40" rx="20" {p.st("#ffffff")}/>'
                f'<path d="M-50 0 a20 20 0 0 1 20 -20 h30 v40 h-30 a20 20 0 0 1 -20 -20" {p.st("#ff6b6b")}/><path d="M-36 -10 h20" stroke="#fff" stroke-width="5" opacity=".6" stroke-linecap="round"/></g>',
        'bus': f'<ellipse cx="0" cy="62" rx="90" ry="9" fill="#000" opacity=".12"/><rect x="-80" y="-52" width="160" height="96" rx="18" {p.st(a)}/>'
               f'<rect x="-80" y="8" width="160" height="14" fill="{dark(a, .2)}"/><rect x="-66" y="-40" width="132" height="34" rx="6" fill="#d0ebff"/>'
               f'<path d="M-60 -6 L-30 -40 h14 L-46 -6 Z" fill="#fff" opacity=".5"/><circle cx="-46" cy="46" r="17" {p.st("#343a40")}/><circle cx="46" cy="46" r="17" {p.st("#343a40")}/>'
               f'<circle cx="-46" cy="46" r="7" fill="#adb5bd"/><circle cx="46" cy="46" r="7" fill="#adb5bd"/><rect x="62" y="-2" width="12" height="10" rx="3" fill="#ffd43b"/>',
        'heart': f'<path d="M0 40 C-70 -10 -40 -60 0 -26 C40 -60 70 -10 0 40 Z" {p.st("#ff6b6b")}/><path d="M-36 -14 q4 -18 22 -16" stroke="#fff" stroke-width="6" opacity=".6" fill="none" stroke-linecap="round"/>',
        'baby': f'<circle cx="0" cy="-20" r="30" {p.st(SKIN[0])}/><ellipse cx="0" cy="34" rx="34" ry="30" {p.st("#ffd8e8")}/>'
                f'<circle cx="-10" cy="-20" r="4" fill="{INK}"/><circle cx="10" cy="-20" r="4" fill="{INK}"/><path d="M-6 -8 q6 6 12 0" stroke="{INK}" stroke-width="3" fill="none"/>',
    }.get(kind, '')
    return _g(x, y, s, o)


# ---------------------------------------------------------------- 배경(그라데이션·원근 층)
def backdrop(p, kind, x, y, w, h):
    a = p.a
    cid, sid, gid = _id('cl'), _id('sky'), _id('gr')
    sky_top, sky_bot = ('#cfe6ff', '#f1f8ff') if kind in ('city', 'park', 'sky') else ('#f8f9fa', '#f8f9fa')
    o = [f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath>'
         f'<linearGradient id="{sid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky_top}"/><stop offset="1" stop-color="{sky_bot}"/></linearGradient>'
         f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ced4da"/><stop offset="1" stop-color="#adb5bd"/></linearGradient></defs>',
         f'<g clip-path="url(#{cid})">', f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{sid})"/>']
    if kind in ('city', 'park', 'sky'):
        o.append(f'<circle cx="{x + w * .82}" cy="{y + h * .17}" r="{h * .1}" fill="#ffe066"/><circle cx="{x + w * .82}" cy="{y + h * .17}" r="{h * .14}" fill="#ffe066" opacity=".25"/>')
        for cx, cy, r in ((.18, .13, .07), (.52, .08, .05)):
            X, Y, R = x + w * cx, y + h * cy, w * r
            o.append(f'<g fill="#ffffff"><ellipse cx="{X}" cy="{Y}" rx="{R * 1.7}" ry="{R * .7}"/><circle cx="{X - R * .5}" cy="{Y - R * .3}" r="{R * .6}"/><circle cx="{X + R * .4}" cy="{Y - R * .45}" r="{R * .75}"/></g>')
        o.append(f'<path d="M{x + w * .6} {y + h * .08} q6 -6 12 0 q6 -6 12 0 M{x + w * .67} {y + h * .14} q5 -5 10 0 q5 -5 10 0" stroke="#868e96" stroke-width="2.5" fill="none"/>')   # 새(사람 머리와 안 겹치게 위쪽)
    if kind == 'city':
        for i, (bx, bh) in enumerate([(.0, .42), (.1, .56), (.21, .38), (.32, .5), (.48, .6), (.62, .44), (.74, .54), (.88, .4)]):   # 먼 건물(옅게)
            o.append(f'<rect x="{x + w * bx}" y="{y + h * (1 - bh) - h * .1}" width="{w * .11}" height="{h * bh}" fill="{light(_mix(a, i), .55)}"/>')
            for r in range(int(bh * 8)):
                o.append(f'<rect x="{x + w * (bx + .025)}" y="{y + h * (1 - bh) - h * .07 + r * h * .06}" width="{w * .06}" height="{h * .02}" fill="#ffffff" opacity=".6"/>')
        o.append(f'<rect x="{x}" y="{y + h * .86}" width="{w}" height="{h * .14}" fill="url(#{gid})"/>')
        o.append(f'<path d="M{x} {y + h * .93} h{w}" stroke="#fff" stroke-width="4" stroke-dasharray="22 18" opacity=".7"/>')
    elif kind == 'park':
        o.append(f'<path d="M{x} {y + h * .64} Q{x + w * .25} {y + h * .56} {x + w * .5} {y + h * .62} T{x + w} {y + h * .58} V{y + h} H{x} Z" fill="#c3fae8"/>')
        o.append(f'<path d="M{x} {y + h * .74} Q{x + w * .3} {y + h * .66} {x + w * .6} {y + h * .72} T{x + w} {y + h * .7} V{y + h} H{x} Z" fill="#8ce99a"/>')
        for tx in (.1, .8):
            X = x + w * tx
            o.append(f'<rect x="{X}" y="{y + h * .48}" width="{w * .028}" height="{h * .26}" fill="#8a5a2b"/>'
                     f'<circle cx="{X + w * .014}" cy="{y + h * .46}" r="{h * .12}" fill="#51cf66"/><circle cx="{X - w * .03}" cy="{y + h * .52}" r="{h * .08}" fill="#40c057"/>'
                     f'<circle cx="{X + w * .05}" cy="{y + h * .4}" r="{h * .07}" fill="#69db7c"/>')
        o.append(''.join(f'<circle cx="{x + w * fx}" cy="{y + h * .8}" r="4" fill="{c}"/>' for fx, c in ((.3, '#ff8787'), (.36, '#ffd43b'), (.62, '#ff8787'), (.7, '#ffffff'))))
    elif kind == 'office':
        o.append(f'<rect x="{x + w * .08}" y="{y + h * .1}" width="{w * .32}" height="{h * .36}" rx="8" fill="#d0ebff" stroke="#ced4da" stroke-width="8"/>')
        o.append(f'<path d="M{x + w * .24} {y + h * .1} v{h * .36} M{x + w * .08} {y + h * .28} h{w * .32}" stroke="#ced4da" stroke-width="6"/>')
        o.append(f'<path d="M{x + w * .12} {y + h * .42} L{x + w * .22} {y + h * .14} h{w * .05} L{x + w * .17} {y + h * .42} Z" fill="#fff" opacity=".5"/>')
        o.append(f'<rect x="{x + w * .62}" y="{y + h * .16}" width="{w * .22}" height="{h * .16}" rx="4" fill="#fff" stroke="#dee2e6" stroke-width="4"/>'
                 f'<path d="M{x + w * .65} {y + h * .28} l{w * .05} {-h * .06} l{w * .04} {h * .03} l{w * .06} {-h * .07}" stroke="{a}" stroke-width="4" fill="none"/>')
        o.append(f'<rect x="{x}" y="{y + h * .8}" width="{w}" height="{h * .2}" fill="#e9ecef"/><path d="M{x} {y + h * .8} h{w}" stroke="#dee2e6" stroke-width="6"/>')
        o.append(f'<rect x="{x + w * .86}" y="{y + h * .58}" width="{w * .08}" height="{h * .22}" rx="6" fill="#c96f4a"/><circle cx="{x + w * .9}" cy="{y + h * .52}" r="{h * .09}" fill="#51cf66"/>')
    elif kind == 'home':
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff4e6"/>')
        o.append(''.join(f'<path d="M{x + w * i / 8} {y} v{h * .78}" stroke="#ffe8cc" stroke-width="10"/>' for i in range(1, 8)))
        o.append(f'<rect x="{x + w * .6}" y="{y + h * .1}" width="{w * .3}" height="{h * .34}" rx="6" fill="#d0ebff" stroke="#e9c46a" stroke-width="10"/>'
                 f'<path d="M{x + w * .75} {y + h * .1} v{h * .34}" stroke="#e9c46a" stroke-width="6"/>')
        o.append(f'<rect x="{x}" y="{y + h * .78}" width="{w}" height="{h * .22}" fill="#e9c46a" opacity=".55"/>'
                 f'<ellipse cx="{x + w * .5}" cy="{y + h * .9}" rx="{w * .36}" ry="{h * .05}" fill="#f08a4b" opacity=".35"/>')
        o.append(f'<rect x="{x + w * .9}" y="{y + h * .56}" width="{w * .07}" height="{h * .22}" rx="6" fill="#c96f4a"/><circle cx="{x + w * .935}" cy="{y + h * .5}" r="{h * .08}" fill="#51cf66"/>')   # 화분
    o.append('</g>')
    return ''.join(o)


def _mix(a, i):
    pal = [a, '#748ffc', '#63e6be', '#ffa94d', '#9775fa', '#4dabf7', '#ff8787', '#20c997']
    return pal[i % len(pal)]


# ---------------------------------------------------------------- 장면(주제별 조합)
SCENES = {   # 이름: (배경, [부품...]) 부품 = (종류, x, y, s, 옵션)
    'tax': ('office', [('person', 120, 40, 1, dict(mood='think', pose='hold', prop='glasses', top='#4c7bd9')),
                       ('thing:doc', 270, 210, 1, {}), ('thing:coin', 300, 330, .8, {})]),
    'housing': ('city', [('building:apartment', 260, 70, .95, {}), ('person', 90, 70, .9, dict(mood='happy', pose='point', hair_style='long', top='#f08a4b'))]),
    'health': ('city', [('building:hospital', 270, 80, .9, {}), ('person', 90, 70, .9, dict(mood='happy', pose='wave', prop='coat', top='#2fae74')),
                        ('thing:pill', 300, 360, .6, {})]),
    'pension': ('park', [('person', 110, 70, .9, dict(age='senior', mood='happy', prop='cane', top='#9775fa')),
                         ('person', 250, 70, .9, dict(age='senior', mood='happy', hair_style='bun', top='#f783ac', skin=1)), ('thing:coin', 340, 120, .6, {})]),
    'job': ('city', [('building:office', 280, 70, .9, {}), ('person', 110, 70, .95, dict(age='youth', mood='happy', pose='wave', prop='backpack', top='#20c997'))]),
    'stock': ('office', [('thing:chart', 290, 120, 1.3, {}), ('person', 110, 60, .95, dict(mood='surprise', pose='point', prop='tie', top='#495057'))]),
    'card': ('city', [('building:store', 280, 80, .85, {}), ('person', 100, 70, .9, dict(mood='happy', pose='hold', hair_style='long', top='#ff8787', skin=1)),
                      ('thing:card', 200, 210, .7, {})]),
    'family': ('home', [('person', 90, 60, .9, dict(mood='happy', top='#4c7bd9')), ('person', 210, 60, .9, dict(mood='happy', hair_style='long', top='#f783ac', skin=1)),
                        ('person', 320, 160, .55, dict(age='child', mood='happy', pose='wave', top='#fcc419'))]),
    'transport': ('city', [('thing:bus', 280, 310, 1.2, {}), ('person', 110, 70, .9, dict(age='youth', mood='happy', pose='hold', top='#748ffc')),
                           ('thing:card', 190, 200, .55, {})]),
    'welfare': ('city', [('building:government', 280, 80, .85, {}), ('person', 100, 70, .9, dict(mood='happy', pose='point', top='#ff922b', skin=2))]),
    'study': ('home', [('thing:laptop', 280, 250, 1.1, {}), ('person', 110, 60, .9, dict(age='youth', mood='think', hair_style='bun', top='#9775fa'))]),
    'money': ('park', [('thing:piggy', 290, 300, 1.3, {}), ('person', 110, 70, .9, dict(mood='happy', pose='point', top='#20c997'))]),
    'city': ('city', [('building:bank', 280, 80, .85, {}), ('person', 100, 70, .9, dict(mood='happy', pose='wave', top='#4c7bd9'))]),
    'park': ('park', [('mascot', 250, 200, .9, dict(say='')), ('person', 100, 70, .9, dict(mood='happy', pose='wave', top='#ff922b'))]),
}
KEYWORDS = [   # 키워드에 이 글자가 있으면 그 장면
    (('연말정산', '세액', '소득공제', '세금', '환급', '공제', '부가세', '종부세'), 'tax'),
    (('청약', '주택', '월세', '전세', '아파트', '집', '임대'), 'housing'),
    (('병원', '의료', '건강', '실손', '보험', '검진', '요양', '본인부담'), 'health'),
    (('연금', '노인', '어르신', '기초', '장기요양'), 'pension'),
    (('취업', '고용', '실업', '구직', '직장', '근로', '최저임금', '월급'), 'job'),
    (('주식', '차트', '지표', '매수', '매도', '캔들', '이동평균', '거래량', '상한가', '하한가', '대차', '외국인'), 'stock'),
    (('카드', '현금영수증', '소비', '쇼핑'), 'card'),
    (('자녀', '출산', '육아', '아동', '부양', '가족', '결혼', '부모'), 'family'),
    (('교통', '버스', 'K패스', '지하철', '자동차'), 'transport'),
    (('지원금', '복지', '바우처', '수당', '지원', '신청'), 'welfare'),
    (('장학금', '교육', '학자금', '배움', '내일배움', '학원'), 'study'),
    (('적금', '저축', '예금', '통장', '청년도약', '이자', '돈'), 'money'),
]


def topic_scene(text):
    """제목에서 가장 먼저 나오는 키워드의 장면(예: 'K패스 환급' → transport, '연말정산 환급' → tax)."""
    text = text or ''
    best = None
    for words, name in KEYWORDS:
        idx = [text.find(w) for w in words if w in text]
        if idx and (best is None or min(idx) < best[0]):
            best = (min(idx), name)
    return best[1] if best else 'city'


def scene(name, x=0, y=0, s=1.0, pen='flat', accent='#1f6feb', backdrop_on=True, seed=None):
    """주제 장면 한 칸(400x420). 사람 피부·머리는 seed로 조금씩 바뀐다."""
    p = Pen(pen, accent)
    rnd = random.Random(seed if seed is not None else name)
    bg, parts = SCENES.get(name, SCENES['city'])
    o = []
    if backdrop_on:
        o.append(backdrop(p, bg, 0, 0, 400, 420))
    for kind, px, py, ps, opt in parts:
        if kind == 'person':
            opt = dict(dict(skin=rnd.randrange(4), hair=rnd.randrange(5)), **opt)
            o.append(person(p, px, py, ps, **opt))
        elif kind.startswith('building:'):
            o.append(building(p, kind.split(':')[1], px - 130 * ps, py, ps))
        elif kind.startswith('thing:'):
            o.append(thing(p, kind.split(':')[1], px, py, ps))
        elif kind == 'mascot':
            o.append(mascot(p, px, py, ps, **opt))
    return _g(x, y, s, ''.join(o))
