"""일러스트 부품(사람·캐릭터·건물·배경·물건) — 2026-12-18 사용자 요청
"만들어진 이미지가 글 위주잖아? 사람, 캐릭터, 건물, 배경 등 그림 이미지도 적절하게 섞어줘".

SVG <g> 조각을 돌려준다. 400x400 칸 기준으로 그리고 x, y, s(배율)로 옮긴다.
    from blog_automation import scene_art as sa
    svg_part = sa.scene('tax', x=700, y=180, s=1.2, pen='flat', accent='#1f6feb')
    sa.topic_scene('연말정산 환급')   # 키워드 → 장면 이름

pen='flat'(티스토리: 테두리 없는 납작한 그림) / 'line'(네이버: 진한 펜 선 + 옅은 색).
장면: tax · housing · health · pension · job · stock · card · family · transport · welfare · study · money · city · park
"""
import random

SKIN = ['#f9d3b4', '#f1c09b', '#e0a982', '#c98d66']
HAIR = ['#2b2118', '#3b2a1a', '#5a3a22', '#1d1d1d', '#8a5a2b', '#b8b8b8']
INK = '#2a2d33'


class Pen:
    def __init__(self, pen='flat', accent='#1f6feb'):
        self.line = pen == 'line'
        self.a = accent

    def st(self, fill, w=3):
        """채움 + (선 그림이면) 진한 외곽선"""
        if self.line:
            return f'fill="{_soft(fill)}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
        return f'fill="{fill}"'


def _soft(c):
    """선 그림용으로 색을 옅게"""
    if not c.startswith('#') or len(c) != 7:
        return c
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % tuple(int(v + (255 - v) * .35) for v in (r, g, b))


def _g(x, y, s, body):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.3f})">{body}</g>'


# ---------------------------------------------------------------- 사람
def person(p, x=0, y=0, s=1.0, age='adult', mood='happy', pose='stand', skin=0, hair=0, hair_style='short',
           top='#4c7bd9', bottom='#3b4250', prop='', flip=False):
    """키 약 300(발끝 y=300). age: adult/senior/youth/child, mood: happy/worry/think/surprise,
    pose: stand/point/wave/hold, hair_style: short/long/bun/bald/cap, prop: glasses/tie/coat/backpack/cane/apron"""
    sk, hc = SKIN[skin % len(SKIN)], (HAIR[-1] if age == 'senior' else HAIR[hair % len(HAIR)])
    k = .72 if age == 'child' else 1.0
    o = []
    # 다리·신발
    o.append(f'<rect x="-34" y="190" width="28" height="100" rx="12" {p.st(bottom)}/>')
    o.append(f'<rect x="6" y="190" width="28" height="100" rx="12" {p.st(bottom)}/>')
    o.append(f'<ellipse cx="-20" cy="294" rx="24" ry="10" {p.st(INK)}/><ellipse cx="20" cy="294" rx="24" ry="10" {p.st(INK)}/>')
    # 몸
    coat = prop == 'coat'
    o.append(f'<path d="M-62 205 Q-66 110 -40 95 L40 95 Q66 110 62 205 Z" {p.st("#ffffff" if coat else top)}/>')
    if coat:
        o.append(f'<path d="M-6 98 L-6 205 M6 98 L6 205" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<rect x="-14" y="120" width="28" height="40" rx="4" {p.st(top)}/>')
    if prop == 'tie':
        o.append(f'<path d="M0 98 l-9 14 l9 60 l9 -60 z" {p.st("#c92a2a")}/>')
    if prop == 'apron':
        o.append(f'<path d="M-38 130 h76 v70 h-76 z" {p.st("#ffffff")}/>')
    if prop == 'backpack':
        o.append(f'<path d="M-40 105 l-8 70" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    # 팔
    arm = lambda side, ang: (f'<g transform="rotate({ang} {side * 52} 110)"><rect x="{side * 52 - 12}" y="105" width="24" height="88" rx="12" '
                             f'{p.st("#ffffff" if coat else top)}/><circle cx="{side * 52}" cy="196" r="14" {p.st(sk)}/></g>')
    left_ang = {'stand': 10, 'point': 10, 'wave': 10, 'hold': -30}[pose]
    right_ang = {'stand': -10, 'point': -110, 'wave': -150, 'hold': 30}[pose]
    o.append(arm(-1, left_ang))
    o.append(arm(1, right_ang))
    if prop == 'cane':
        o.append(f'<path d="M78 170 v120 M78 170 q0 -16 -16 -16" fill="none" stroke="#7a4e2d" stroke-width="8" stroke-linecap="round"/>')
    # 목·머리
    o.append(f'<rect x="-12" y="78" width="24" height="22" {p.st(sk)}/>')
    o.append(f'<circle cx="0" cy="45" r="46" {p.st(sk)}/>')
    if hair_style == 'long':
        o.append(f'<path d="M-50 40 Q-54 -12 0 -8 Q54 -12 50 40 L50 95 Q30 70 30 40 Q0 20 -30 40 Q-30 70 -50 95 Z" {p.st(hc)}/>')
    elif hair_style == 'bun':
        o.append(f'<path d="M-48 38 Q-50 -10 0 -8 Q50 -10 48 38 Q30 14 0 14 Q-30 14 -48 38 Z" {p.st(hc)}/><circle cx="0" cy="-14" r="18" {p.st(hc)}/>')
    elif hair_style == 'cap':
        o.append(f'<path d="M-48 30 Q-46 -12 0 -10 Q46 -12 48 30 Z" {p.st(p.a)}/><path d="M10 26 h52 q6 0 0 8 h-52 z" {p.st(p.a)}/>')
    elif hair_style != 'bald':
        o.append(f'<path d="M-48 36 Q-50 -10 0 -6 Q50 -10 48 36 Q36 12 0 16 Q-36 12 -48 36 Z" {p.st(hc)}/>')
    else:
        o.append(f'<path d="M-46 40 q-4 -14 6 -18 M46 40 q4 -14 -6 -18" stroke="{hc}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    # 얼굴
    eye = (f'<circle cx="-16" cy="46" r="5" fill="{INK}"/><circle cx="16" cy="46" r="5" fill="{INK}"/>' if mood != 'surprise'
           else f'<circle cx="-16" cy="44" r="7" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="16" cy="44" r="7" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    mouth = {'happy': f'<path d="M-14 64 q14 14 28 0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>',
             'worry': f'<path d="M-12 70 q12 -10 24 0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>',
             'think': f'<path d="M-10 68 h18" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>',
             'surprise': f'<ellipse cx="0" cy="68" rx="8" ry="10" fill="{INK}"/>'}[mood]
    o.append(eye + mouth)
    o.append('<circle cx="-30" cy="60" r="8" fill="#ff9aa2" opacity=".6"/><circle cx="30" cy="60" r="8" fill="#ff9aa2" opacity=".6"/>')
    if mood == 'worry':
        o.append(f'<path d="M40 10 q8 14 0 20 q-8 -6 0 -20" fill="#74c0fc" stroke="{INK}" stroke-width="2"/>')
    if mood == 'think':
        o.append(f'<circle cx="62" cy="-4" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="78" cy="-22" r="10" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    if age == 'senior':
        o.append(f'<path d="M-30 30 h18 M12 30 h18" stroke="{INK}" stroke-width="3"/>')
    if prop == 'glasses' or age == 'senior':
        o.append(f'<circle cx="-16" cy="46" r="13" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="16" cy="46" r="13" fill="none" stroke="{INK}" stroke-width="3"/><path d="M-3 46 h6" stroke="{INK}" stroke-width="3"/>')
    body = ''.join(o)
    if flip:
        body = f'<g transform="scale(-1 1)">{body}</g>'
    return _g(x, y + 300 * s * (1 - k), s * k, body)   # 어린이는 작게(발끝 높이는 같게)


def mascot(p, x=0, y=0, s=1.0, color=None, mood='happy', say=''):
    """동글이 캐릭터(귀 달린 둥근 몸). 바닥 y=200 기준."""
    c = color or p.a
    o = [f'<ellipse cx="0" cy="196" rx="70" ry="10" fill="#000" opacity=".12"/>',
         f'<path d="M-52 40 l-10 -46 l36 26 z M52 40 l10 -46 l-36 26 z" {p.st(c)}/>',
         f'<ellipse cx="0" cy="110" rx="84" ry="88" {p.st(c)}/>',
         f'<ellipse cx="0" cy="130" rx="50" ry="44" {p.st("#ffffff")}/>',
         f'<circle cx="-28" cy="88" r="9" fill="{INK}"/><circle cx="28" cy="88" r="9" fill="{INK}"/>',
         f'<circle cx="-25" cy="85" r="3" fill="#fff"/><circle cx="31" cy="85" r="3" fill="#fff"/>',
         '<circle cx="-50" cy="108" r="10" fill="#ff9aa2" opacity=".7"/><circle cx="50" cy="108" r="10" fill="#ff9aa2" opacity=".7"/>',
         (f'<path d="M-14 112 q14 14 28 0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' if mood == 'happy'
          else f'<ellipse cx="0" cy="116" rx="8" ry="10" fill="{INK}"/>')]
    if say:
        w = 30 + sum(26 if ord(ch) > 127 else 15 for ch in say)
        o.append(f'<path d="M40 -40 h{w} a20 20 0 0 1 20 20 v28 a20 20 0 0 1 -20 20 h{-w + 30} l-22 20 l4 -20 a20 20 0 0 1 -2 0 '
                 f'a20 20 0 0 1 -20 -20 v-28 a20 20 0 0 1 20 -20 z" fill="#fff" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<text x="{40 + w / 2 + 10:.0f}" y="-3" font-family="Jua" font-size="26" text-anchor="middle" fill="{INK}">{say}</text>')
    return _g(x, y, s, ''.join(o))


# ---------------------------------------------------------------- 건물
def building(p, kind='house', x=0, y=0, s=1.0):
    """바닥 y=300, 너비 약 260."""
    a = p.a
    win = lambda wx, wy, ww=34, wh=34: f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="4" {p.st("#cfe8ff", 2)}/>'
    o = []
    if kind == 'house':
        o += [f'<rect x="-110" y="140" width="220" height="160" {p.st("#fff4e0")}/>', f'<path d="M-135 150 L0 40 L135 150 Z" {p.st("#e8590c")}/>',
              f'<rect x="-26" y="210" width="52" height="90" rx="4" {p.st("#8a5a2b")}/>', win(-90, 180, 44, 40), win(46, 180, 44, 40),
              f'<rect x="60" y="60" width="26" height="50" {p.st("#9aa5b1")}/>']
    elif kind == 'apartment':
        o += [f'<rect x="-120" y="20" width="140" height="280" {p.st("#e9ecef")}/>', f'<rect x="30" y="80" width="100" height="220" {p.st("#dee2e6")}/>']
        o += [win(-104 + c * 44, 40 + r * 48, 30, 30) for r in range(5) for c in range(3)]
        o += [win(44 + c * 42, 100 + r * 48, 28, 28) for r in range(4) for c in range(2)]
    elif kind in ('bank', 'government'):
        roof = a if kind == 'bank' else '#495057'
        o += [f'<rect x="-130" y="270" width="260" height="30" {p.st("#ced4da")}/>', f'<path d="M-140 110 L0 30 L140 110 Z" {p.st(roof)}/>',
              f'<rect x="-130" y="110" width="260" height="22" {p.st("#adb5bd")}/>']
        o += [f'<rect x="{-110 + i * 56}" y="132" width="28" height="138" {p.st("#f8f9fa")}/>' for i in range(5)]
        o.append(f'<text x="0" y="90" font-family="Jua" font-size="40" text-anchor="middle" fill="#fff">{"₩" if kind == "bank" else "★"}</text>')
    elif kind == 'hospital':
        o += [f'<rect x="-120" y="60" width="240" height="240" {p.st("#ffffff")}/>', f'<rect x="-40" y="20" width="80" height="60" {p.st("#ffffff")}/>',
              f'<path d="M-12 30 h24 v14 h14 v24 h-14 v14 h-24 v-14 h-14 v-24 h14 z" fill="#e03131"/>',
              f'<rect x="-30" y="230" width="60" height="70" {p.st("#a5d8ff")}/>']
        o += [win(-100 + c * 56, 110 + r * 56) for r in range(2) for c in range(4)]
    elif kind == 'school':
        o += [f'<rect x="-130" y="120" width="260" height="180" {p.st("#ffe8cc")}/>', f'<rect x="-36" y="60" width="72" height="90" {p.st("#ffd8a8")}/>',
              f'<path d="M-46 64 L0 20 L46 64 Z" {p.st("#c92a2a")}/>', f'<circle cx="0" cy="100" r="18" {p.st("#fff")}/>',
              f'<rect x="-22" y="240" width="44" height="60" {p.st("#8a5a2b")}/>']
        o += [win(-114 + c * 60, 160) for c in (0, 1)] + [win(54 + c * 40, 160) for c in (0, 1)]
    elif kind == 'office':
        o += [f'<rect x="-90" y="0" width="180" height="300" {p.st("#5c7cfa")}/>']
        o += [f'<rect x="{-72 + c * 50}" y="{20 + r * 40}" width="36" height="26" {p.st("#dbe4ff", 2)}/>' for r in range(6) for c in range(3)]
    elif kind == 'store':
        o += [f'<rect x="-120" y="110" width="240" height="190" {p.st("#fff9db")}/>',
              ''.join(f'<path d="M{-120 + i * 40} 110 h40 l0 30 a20 20 0 0 1 -40 0 z" {p.st(a if i % 2 else "#ffffff")}/>' for i in range(6)),
              f'<rect x="-100" y="170" width="120" height="90" {p.st("#cfe8ff", 2)}/>', f'<rect x="40" y="170" width="56" height="130" {p.st("#8a5a2b")}/>']
    return _g(x, y, s, ''.join(o))


# ---------------------------------------------------------------- 물건
def thing(p, kind, x=0, y=0, s=1.0):
    """약 120x120 칸."""
    a = p.a
    o = {
        'phone': f'<rect x="-40" y="-70" width="80" height="140" rx="14" {p.st(INK)}/><rect x="-32" y="-56" width="64" height="104" rx="4" fill="#e7f5ff"/>'
                 f'<rect x="-22" y="-40" width="44" height="10" rx="3" fill="{a}"/><rect x="-22" y="-22" width="30" height="8" rx="3" fill="#adb5bd"/>',
        'doc': f'<path d="M-44 -60 h64 l24 24 v96 h-88 z" {p.st("#ffffff")}/><path d="M-28 -20 h56 M-28 0 h56 M-28 20 h40" stroke="#adb5bd" stroke-width="6" stroke-linecap="round"/>'
               f'<circle cx="26" cy="38" r="14" fill="none" stroke="#e03131" stroke-width="4"/>',
        'card': f'<rect x="-60" y="-38" width="120" height="76" rx="10" {p.st(a)}/><rect x="-60" y="-20" width="120" height="14" fill="{INK}" opacity=".35"/>'
                f'<rect x="-44" y="8" width="26" height="18" rx="3" fill="#ffd43b"/>',
        'coin': f'<circle cx="-14" cy="10" r="40" {p.st("#ffd43b")}/><circle cx="20" cy="-10" r="40" {p.st("#fcc419")}/>'
                f'<text x="20" y="4" font-family="Jua" font-size="40" text-anchor="middle" fill="#e67700">₩</text>',
        'calendar': f'<rect x="-56" y="-50" width="112" height="104" rx="10" {p.st("#ffffff")}/><rect x="-56" y="-50" width="112" height="28" rx="10" {p.st(a)}/>'
                    + ''.join(f'<rect x="{-42 + c * 22}" y="{-10 + r * 20}" width="14" height="12" rx="2" fill="{"#e03131" if (r, c) == (1, 2) else "#dee2e6"}"/>' for r in range(3) for c in range(4)),
        'piggy': f'<ellipse cx="0" cy="6" rx="58" ry="46" {p.st("#ffc9c9")}/><circle cx="52" cy="0" r="16" {p.st("#ffa8a8")}/><path d="M-30 -36 l8 -18 l12 16" {p.st("#ffc9c9")}/>'
                 f'<rect x="-10" y="-44" width="26" height="6" rx="3" fill="{INK}"/><circle cx="24" cy="-8" r="5" fill="{INK}"/>',
        'chart': f'<rect x="-64" y="-56" width="128" height="104" rx="8" {p.st("#ffffff")}/><path d="M-48 30 L-18 0 L8 14 L44 -34" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M44 -34 l-16 2 m16 -2 l-2 16" stroke="{a}" stroke-width="7" stroke-linecap="round"/>',
        'magnifier': f'<circle cx="-10" cy="-10" r="38" {p.st("#e7f5ff")}/><circle cx="-10" cy="-10" r="38" fill="none" stroke="{INK}" stroke-width="9"/>'
                     f'<path d="M18 18 L52 52" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>',
        'laptop': f'<rect x="-60" y="-50" width="120" height="78" rx="8" {p.st(INK)}/><rect x="-52" y="-42" width="104" height="62" fill="#d0ebff"/>'
                  f'<path d="M-76 28 h152 l-10 16 h-132 z" {p.st("#adb5bd")}/>',
        'pill': f'<rect x="-50" y="-20" width="100" height="40" rx="20" {p.st("#ffffff")}/><path d="M0 -20 v40" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M-50 0 a20 20 0 0 1 20 -20 h30 v40 h-30 a20 20 0 0 1 -20 -20" {p.st("#ff8787")}/>',
        'bus': f'<rect x="-80" y="-50" width="160" height="90" rx="16" {p.st(a)}/><rect x="-66" y="-38" width="132" height="34" rx="6" fill="#d0ebff"/>'
               f'<circle cx="-46" cy="44" r="16" {p.st(INK)}/><circle cx="46" cy="44" r="16" {p.st(INK)}/>',
        'heart': f'<path d="M0 40 C-70 -10 -40 -60 0 -26 C40 -60 70 -10 0 40 Z" {p.st("#ff6b6b")}/>',
        'baby': f'<circle cx="0" cy="-20" r="30" {p.st(SKIN[0])}/><ellipse cx="0" cy="34" rx="34" ry="30" {p.st("#ffd8e8")}/>'
                f'<circle cx="-10" cy="-20" r="4" fill="{INK}"/><circle cx="10" cy="-20" r="4" fill="{INK}"/><path d="M-6 -8 q6 6 12 0" stroke="{INK}" stroke-width="3" fill="none"/>',
    }.get(kind, '')
    return _g(x, y, s, o)


# ---------------------------------------------------------------- 배경
def backdrop(p, kind, x, y, w, h):
    """x, y, w, h 칸을 채우는 배경(하늘·바닥 포함)."""
    a = p.a
    o = [f'<clipPath id="bd{kind}{int(x)}{int(y)}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath>',
         f'<g clip-path="url(#bd{kind}{int(x)}{int(y)})">']
    if kind in ('city', 'park', 'sky'):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e7f5ff"/>')
        o.append(f'<circle cx="{x + w * .82}" cy="{y + h * .2}" r="{h * .09}" fill="#ffd43b"/>')
        for cx, cy, r in ((.2, .16, .07), (.55, .1, .05)):
            o.append(f'<ellipse cx="{x + w * cx}" cy="{y + h * cy}" rx="{w * r * 1.6}" ry="{h * r * .8}" fill="#ffffff"/>')
    if kind == 'city':
        for i, (bx, bh) in enumerate([(.02, .5), (.14, .66), (.27, .44), (.4, .58), (.56, .7), (.7, .48), (.83, .62)]):
            o.append(f'<rect x="{x + w * bx}" y="{y + h * (1 - bh)}" width="{w * .12}" height="{h * bh}" fill="{_mix(a, i)}" opacity=".5"/>')
        o.append(f'<rect x="{x}" y="{y + h * .88}" width="{w}" height="{h * .12}" fill="#adb5bd"/>')
    elif kind == 'park':
        o.append(f'<path d="M{x} {y + h * .72} Q{x + w * .3} {y + h * .6} {x + w * .6} {y + h * .7} T{x + w} {y + h * .66} V{y + h} H{x} Z" fill="#b2f2bb"/>')
        for tx in (.12, .78):
            o.append(f'<rect x="{x + w * tx}" y="{y + h * .5}" width="{w * .025}" height="{h * .25}" fill="#8a5a2b"/>'
                     f'<circle cx="{x + w * (tx + .012)}" cy="{y + h * .46}" r="{h * .12}" fill="#69db7c"/>')
    elif kind == 'office':
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f1f3f5"/>')
        o.append(f'<rect x="{x + w * .08}" y="{y + h * .12}" width="{w * .3}" height="{h * .34}" rx="8" fill="#d0ebff"/>')
        o.append(f'<path d="M{x + w * .23} {y + h * .12} v{h * .34} M{x + w * .08} {y + h * .29} h{w * .3}" stroke="#fff" stroke-width="6"/>')
        o.append(f'<rect x="{x}" y="{y + h * .8}" width="{w}" height="{h * .2}" fill="#dee2e6"/>')
    elif kind == 'home':
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff4e6"/>')
        o.append(f'<rect x="{x + w * .62}" y="{y + h * .12}" width="{w * .28}" height="{h * .32}" rx="6" fill="#d0ebff" stroke="#e9c46a" stroke-width="8"/>')
        o.append(f'<rect x="{x}" y="{y + h * .78}" width="{w}" height="{h * .22}" fill="#e9c46a" opacity=".5"/>')
    o.append('</g>')
    return ''.join(o)


def _mix(a, i):
    pal = [a, '#748ffc', '#63e6be', '#ffa94d', '#9775fa', '#4dabf7', '#ff8787']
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
    for words, name in KEYWORDS:
        if any(w in (text or '') for w in words):
            return name
    return 'city'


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
