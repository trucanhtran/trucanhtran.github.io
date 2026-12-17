"""Pixel-art chibi sprite builder for the portfolio.

One character (shared head, hair and face) with a body per outfit.
Each sheet is 5 frames of 36x40 px, left to right:
    idle, blink, action frame 0, action frame 1, happy

Drawing coordinates are "logical": the top of the head is y=1 and the
feet end at y=35. Every frame is shifted down by DY rows so items can be
raised above the head (negative logical y).

Usage:
    python3 tools/chibi.py assets/img/chibi           # writes <sheet>.png
    python3 tools/chibi.py assets/img/chibi --preview # also writes preview-<sheet>.png (8x)
"""
import sys
from PIL import Image

W, H, DY = 36, 40, 3

PAL = {
    # character
    'K': '#2a2133',  # outline
    'H': '#4a3652',  # hair
    'h': '#6e5580',  # hair shine
    'S': '#ffe3d2',  # skin
    's': '#f3c0a6',  # skin shade
    'B': '#ffa3bd',  # blush
    'E': '#2a2133',  # eyes
    'I': '#8a6a9c',  # iris
    'W': '#ffffff',
    'M': '#e0708c',  # mouth
    # leather jacket outfit
    'J': '#9a6446', 'j': '#744631', 'L': '#c48d66',
    'T': '#2f2838',  # black top
    'N': '#ffd45c', 'n': '#f2b84b',  # gold
    'P': '#6b7fc4', 'p': '#5468a8',  # jeans
    'O': '#ffffff', 'o': '#d8d0e6',  # sneakers
    # adventurer
    'V': '#86c5f0', 'v': '#5f9fd6',  # vest
    'C': '#fff1d6', 'c': '#ecd6ad',  # cream shirt
    'R': '#8a5a3c', 'r': '#6b4630',  # leather straps / wood
    'D': '#c08f63', 'd': '#9a6c44',  # shorts
    'G': '#6b4630', 'g': '#87593b',  # boots
    'F': '#ff9fb8', 'f': '#ef7fa4',  # scarf / pink accents
    # builder
    'Y': '#ffd45c', 'y': '#f2b84b',  # hard hat
    'A': '#ffab5c', 'a': '#f28c3a',  # safety vest
    'w': '#fff6e0',                  # reflective stripe
    '8': '#a9d3f5', '9': '#86b9e6',  # shirt
    'Q': '#b4bacd', 'q': '#7f86a0',  # hammer head
    # party dress
    'Z': '#ffb8d2', 'z': '#f493b6',
    # graduate
    'U': '#4d4c80', 'u': '#3b3a68',
    # items and confetti
    '4': '#ffe3ee', '5': '#ffafcc', '6': '#ef7fa4',
    '1': '#a2d2ff', '2': '#9be7b4', '3': '#ffe27a',
}


class Grid:
    def __init__(self):
        self.g = [['.'] * W for _ in range(H)]

    def p(self, x, y, c):
        y += DY
        if 0 <= x < W and 0 <= y < H:
            self.g[y][x] = c

    def row(self, y, x0, txt):
        for i, c in enumerate(txt):
            if c not in ' .':
                self.p(x0 + i, y, c)

    def blit(self, x, y, rows):
        for j, r in enumerate(rows):
            self.row(y + j, x, r)

    def image(self):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        for y in range(H):
            for x in range(W):
                c = self.g[y][x]
                if c != '.':
                    hx = PAL[c]
                    im.putpixel((x, y), tuple(int(hx[i:i + 2], 16) for i in (1, 3, 5)) + (255,))
        return im


# ---------------------------------------------------------------- head & hair

def back_hair(g):
    for y in range(9, 23):
        g.row(y, 4, 'K' + 'H' * 22 + 'K')
    for y in range(23, 27):
        g.row(y, 3, 'K' + 'H' * 24 + 'K')
    g.row(27, 3, 'KHHHK' + ' ' * 16 + 'KHHHK')
    g.row(28, 3, 'K K K' + ' ' * 16 + 'K K K')
    g.row(28, 4, 'H H'); g.row(28, 25, 'H H')
    g.row(29, 4, 'K K' + ' ' * 18 + 'K K')


def head(g, eyes='open', bare_top=True):
    top = {
        1: '        KKKKKKKK        ',
        2: '      KKHHHHHHHHKK      ',
        3: '     KHHHHHHHHHHHHK     ',
        4: '    KHHHHHHHHHHHHHHK    ',
        5: '   KHHHHHHHHHHHHHHHHK   ',
        6: '  KHHHHHHHHHHHHHHHHHHK  ',
        7: ' KHHHHHHHHHHHHHHHHHHHHK ',
        8: 'KHHHHHHHHHHHHHHHHHHHHHHK',
        9: 'KHHHHHHHHHHHHHHHHHHHHHHK',
    }
    for y, txt in top.items():
        g.row(y, 4, txt)
    if bare_top:
        g.row(3, 11, 'hhh'); g.row(4, 9, 'hh'); g.row(4, 17, 'hhh'); g.row(5, 8, 'h')
    face = {
        10: 'HHHHHHHHSSHHHHHHHH',
        11: 'sHHssHssssssHssHHs',
        12: 'SSSEESSSSSSSSEESSS',
        13: 'SSSWESSSSSSSSWESSS',
        14: 'SSSEESSSSSSSSEESSS',
        15: 'SSSIISSSSSSSSIISSS',
        16: 'SSBBSSSSMMSSSSBBSS',
        17: 'HsSSSSSSSSSSSSSSsH',
        18: 'HHKKKKKKKKKKKKKKHH',
    }
    blank = 'S' * 18
    if eyes == 'closed':
        face[12] = face[13] = face[15] = blank
        face[14] = 'SSEEESSSSSSSSEEESS'
    if eyes == 'happy':
        face[12] = face[15] = blank
        face[13] = 'SSSEESSSSSSSSEESSS'
        face[14] = 'SSESSESSSSSSESSESS'
    for y, txt in face.items():
        g.row(y, 4, 'KHH' + txt + 'HHK')


# ---------------------------------------------------------------- arms

def arm_left_down(g, sl, sh, skin_from=26):
    g.row(19, 7, 'KK')
    for y in range(20, 26):
        g.row(y, 6, 'K' + (sl + sh if y < skin_from else 'Ss'))
    g.row(26, 6, 'KSS')
    g.row(27, 7, 'KK')


def arm_right_down(g, sl, sh, skin_from=26):
    g.row(19, 23, 'KK')
    for y in range(20, 26):
        g.row(y, 23, (sh + sl if y < skin_from else 'sS') + 'K')
    g.row(26, 23, 'SSK')
    g.row(27, 23, 'KK')


def arm_right_raised(g, frame, sl, sh, fsl=None, fsh=None):
    """Right arm raised beside the head. Returns the (x, y) just above the hand's centre."""
    fsl = fsl or sl
    fsh = fsh or sh
    g.row(18, 23, 'KKKK')
    g.row(19, 23, sl * 4 + 'K')
    g.row(20, 23, sh * 3 + 'KK')
    g.row(21, 23, 'KKK')
    if frame == 0:
        for y in (15, 16, 17, 18):
            g.row(y, 26, 'K' + fsl + fsh + 'K')
        g.row(19, 26, sl + sl + sh + 'K')
        g.row(14, 26, 'KSSK')
        g.row(13, 25, 'KSSSSK')
        g.row(12, 25, 'KSSSSK')
        g.row(11, 26, 'KKKK')
        return 27, 10
    g.row(18, 26, 'K' + fsl + fsh + 'K')
    g.row(17, 27, 'K' + fsl + fsh + 'K')
    g.row(16, 27, 'K' + fsl + fsh + 'K')
    g.row(19, 26, sl + sl + sh + 'K')
    g.row(15, 27, 'KSSK')
    g.row(14, 27, 'KSSSSK')
    g.row(13, 27, 'KSSSSK')
    g.row(12, 28, 'KKKK')
    return 29, 11


# ---------------------------------------------------------------- items

GEM = [
    ' KKKKK ',
    'K4W556K',
    'KKKKKKK',
    ' K556K ',
    '  K6K  ',
    '   K   ',
]
TROPHY = [
    'KKKKKKK',
    'KWNNNnK',
    'KWNNNnK',
    ' KNNnK ',
    '  KnK  ',
    '  KnK  ',
    ' KKKKK ',
    ' KnnnK ',
    ' KKKKK ',
]
CAP_SMALL = [
    ' KKKKKKKK ',
    'KUUUUUUUUK',
    ' KKKKKKKK ',
    '  KUUUUK N',
    '  KKKKKK N',
]
SPARK = [' 3 ', '3W3', ' 3 ']


def confetti(g, cells):
    for x, y, c in cells:
        g.p(x, y, c)


# ---------------------------------------------------------------- outfits

def body_jacket(g, lift=None):
    torso = {
        19: 'KJJJjsSSsjJJJK',
        20: 'KJLJJjTTjJJJJK',
        21: 'KJLJJjNNjJJJJK',
        22: 'KJLJJjTTjJJJJK',
        23: 'KJLJJjTTjJJJJK',
        24: 'KJJJJjTTjJJJJK',
        25: 'KjJJJjTTjJJJjK',
        26: 'KjjjjjTTjjjjjK',
    }
    for y, txt in torso.items():
        g.row(y, 9, txt)
    g.row(27, 10, 'KPPPPPPPPPPK')
    g.row(28, 10, 'KPPPPppPPPPK')
    legs(g, [('KPPPPK', 'KPPPPK'), ('KpPPPK', 'KPPPpK'), ('KpPPPK', 'KPPPpK'), ('KPPPPK', 'KPPPPK'),
             ('KOOOOK', 'KOOOOK'), ('KoooK ', ' KoooK'), ('KKKKK ', ' KKKKK')], lift)


def legs(g, rows, lift=None):
    """rows: (left, right) 6-char strings for y=29..35. lift='L'/'R' raises that foot a pixel."""
    for i, (left, right) in enumerate(rows):
        y = 29 + i
        ly = y - 1 if lift == 'L' and i >= 1 else y
        ry = y - 1 if lift == 'R' and i >= 1 else y
        g.row(ly, 10, left)
        g.row(ry, 16, right)


def body_adventurer(g, lift=None):
    torso = {
        19: 'KFFFFFFFFFFFFK',
        20: 'KffffffffffffK',
        21: 'KVRvCCCCCCvRVK',
        22: 'KVRvCCCCCCvRVK',
        23: 'KRRRRRNNRRRRRK',
        24: 'KVVVCCCCCCVVVK',
        25: 'KvVVCCCCCCVVvK',
        26: 'KvvvccccccvvvK',
    }
    for y, txt in torso.items():
        g.row(y, 9, txt)
    g.row(27, 10, 'KDDDDDDDDDDK')
    g.row(28, 10, 'KDDDDddDDDDK')
    legs(g, [('KDDDDK', 'KDDDDK'), ('KsSSSK', 'KSSSsK'), ('KsSSSK', 'KSSSsK'), ('KGGGGK', 'KGGGGK'),
             ('KGgGGK', 'KGGgGK'), ('KGGGK ', ' KGGGK'), ('KKKKK ', ' KKKKK')], lift)


def body_builder(g, lift=None):
    torso = {
        19: 'KAAAAsSSsAAAAK',
        20: 'KAAAA8888AAAAK',
        21: 'KAAAA8888AAAAK',
        22: 'Kwwww8888wwwwK',
        23: 'KAAAA8888AAAAK',
        24: 'KaAAA8888AAAaK',
        25: 'KRRRRRNNRRRRRK',
        26: 'Kaaaa9999aaaaK',
    }
    for y, txt in torso.items():
        g.row(y, 9, txt)
    g.row(27, 10, 'KPPPPPPPPPPK')
    g.row(28, 10, 'KPPPPppPPPPK')
    legs(g, [('KPPPPK', 'KPPPPK'), ('KpPPPK', 'KPPPpK'), ('KpPPPK', 'KPPPpK'), ('KGGGGK', 'KGGGGK'),
             ('KGgGGK', 'KGGgGK'), ('KGGGK ', ' KGGGK'), ('KKKKK ', ' KKKKK')], lift)


def body_party(g, lift=None):
    torso = {
        19: 'KZZZzsSSszZZZK',
        20: 'KZZZZzWWzZZZZK',
        21: 'KZZZZZWWZZZZZK',
        22: 'KZZZZZZZZZZZZK',
        23: 'KffffffffffffK',
    }
    for y, txt in torso.items():
        g.row(y, 9, txt)
    g.row(24, 8, 'KZZZZZZZZZZZZZZK')
    g.row(25, 7, 'KZZZZZZZZZZZZZZZZK')
    g.row(26, 6, 'KZZzZZZzZZZZzZZZzZZK')
    g.row(27, 6, 'KzZZZzZZZZZZzZZZZzZK')
    g.row(28, 6, 'KWWWWWWWWWWWWWWWWWWK')
    g.row(29, 6, 'KKKKKKKKKKKKKKKKKKKK')
    for y in (30, 31):
        g.row(y, 11, 'KSSK'); g.row(y, 17, 'KSSK')
    for y in (32, 33):
        g.row(y, 11, 'KWWK'); g.row(y, 17, 'KWWK')
    g.row(34, 10, 'KfffK'); g.row(34, 17, 'KfffK')
    g.row(35, 10, 'KKKKK'); g.row(35, 17, 'KKKKK')


def body_graduate(g, lift=None):
    torso = {
        19: 'KUUUWsSSsWUUUK',
        20: 'KUUUUWSSWUUUUK',
        21: 'KUUUNUWWUNUUUK',
        22: 'KUUUNUUUUNUUUK',
        23: 'KUUUNUUUUNUUUK',
        24: 'KuUUNUUUUNUUuK',
        25: 'KuUUNUUUUNUUuK',
        26: 'KUUUnUUUUnUUUK',
        27: 'KuUUUUUUUUUUuK',
        28: 'KUUUUUUUUUUUUK',
        29: 'KuUUUuUUuUUUuK',
        30: 'KUuUUUUUUUUuUK',
        31: 'KKKKKKKKKKKKKK',
    }
    for y, txt in torso.items():
        g.row(y, 9, txt)
    g.row(32, 11, 'KSSK'); g.row(32, 17, 'KSSK')
    g.row(33, 11, 'KSSK'); g.row(33, 17, 'KSSK')
    g.row(34, 10, 'KTTTK'); g.row(34, 17, 'KTTTK')
    g.row(35, 10, 'KKKKK'); g.row(35, 17, 'KKKKK')


# ---------------------------------------------------------------- hats

def hard_hat(g):
    g.row(-1, 11, 'K' * 10)
    g.row(0, 9, 'KK' + 'Y' * 10 + 'KK')
    g.row(1, 8, 'K' + 'YWW' + 'Y' * 11 + 'K')
    g.row(2, 7, 'K' + 'YW' + 'Y' * 14 + 'K')
    g.row(3, 7, 'K' + 'Y' * 16 + 'K')
    g.row(4, 6, 'K' + 'Y' * 18 + 'K')
    g.row(5, 6, 'K' + 'Y' * 18 + 'K')
    for y in range(0, 6):
        g.row(y, 15, 'yy')
    g.row(6, 4, 'K' + 'y' * 22 + 'K')
    g.row(7, 4, 'K' * 24)


def mortarboard(g):
    g.row(-2, 10, 'K' * 12)
    g.row(-1, 7, 'KKK' + 'U' * 12 + 'KKK')
    g.row(0, 5, 'K' + 'U' * 20 + 'K')
    g.row(1, 7, 'KKK' + 'U' * 12 + 'KKK')
    g.row(2, 9, 'K' + 'u' * 12 + 'K')
    g.row(3, 8, 'K' + 'U' * 14 + 'K')
    g.row(4, 8, 'K' * 16)
    g.row(-1, 15, 'NN')
    g.row(0, 17, 'nnnnnnn')
    for y in (1, 2, 3):
        g.row(y, 24, 'KNK')
    g.row(4, 23, 'KNNNK')
    g.row(5, 23, 'KNNNK')
    g.row(6, 24, 'KKK')


def bow(g):
    g.blit(18, 0, [
        ' KK   KK ',
        'KZZK KZZK',
        'KZzZKZzZK',
        'KZZKfKZZK',
        ' KK   KK ',
    ])


# ---------------------------------------------------------------- actions

def act_wave(g, frame, sl, sh):
    arm_right_raised(g, frame, sl, sh)


def act_item(g, frame, sl, sh):
    x, y = arm_right_raised(g, 0, sl, sh)
    g.blit(x - 3, y - 5, GEM)
    if frame == 1:
        g.blit(x - 7, y - 8, SPARK)
        g.blit(x + 4, y - 6, SPARK)
        g.blit(x + 3, y - 1, SPARK)


def act_hammer(g, frame, sl, sh):
    if frame == 0:
        x, y = arm_right_raised(g, 0, sl, sh)
        g.blit(x - 3, y - 8, [
            'KKKKKKK',
            'KQQQQqK',
            'KKKKKKK',
            '  KRK  ',
            '  KRK  ',
            '  KRK  ',
            '  KRK  ',
            '  KRK  ',
            '  KRK  ',
        ])
        return
    # strike: arm swings down to the right, hammer head hits the ground
    g.row(18, 23, 'KKK')
    g.row(19, 23, sl * 3 + 'K')
    g.row(20, 23, sh + sl + sl + 'K')
    g.row(21, 24, 'K' + sl + sl + 'K')
    g.row(22, 25, 'K' + sl + sh + 'K')
    g.row(23, 25, 'K' + sl + sh + 'K')
    g.row(24, 26, 'KSSK')
    g.row(25, 26, 'KSSK')
    g.row(26, 26, 'KKKK')
    g.blit(25, 26, [
        '  KRK   ',
        '  KRK   ',
        '  KRK   ',
        '  KRK   ',
        'KKKKKKKK',
        'KQQQQQqK',
        'KKKKKKKK',
    ])
    confetti(g, [(23, 30, '3'), (24, 29, '3'), (34, 30, '3'), (33, 29, '3'), (23, 33, '3'), (34, 33, '3')])


def act_trophy(g, frame, sl, sh):
    x, y = arm_right_raised(g, 0, sl, sh, 'S', 's')
    g.blit(x - 3, y - 8, TROPHY)
    if frame == 1:
        confetti(g, [
            (20, -2, '1'), (23, -1, '5'), (33, -2, '2'), (34, 2, '3'), (21, 2, '3'),
            (31, 6, '5'), (34, 8, '1'), (19, 5, '2'), (32, -3, '5'), (25, -3, '3'),
        ])
        g.blit(x + 3, y - 10, SPARK)


def act_toss(g, frame, sl, sh):
    if frame == 0:
        x, y = arm_right_raised(g, 0, sl, sh)
        g.blit(x - 4, y - 4, CAP_SMALL)
        return
    x, y = arm_right_raised(g, 1, sl, sh)
    g.blit(x - 4, y - 14, CAP_SMALL)
    g.blit(x - 8, y - 12, SPARK)
    g.blit(x + 4, y - 8, SPARK)


def act_walk(g, frame, sl, sh):
    arm_right_down(g, sl, sh)


# ---------------------------------------------------------------- sheets

SHEETS = {
    'jacket': dict(body=body_jacket, sleeve=('J', 'j'), action=act_wave),
    'adventurer': dict(body=body_adventurer, sleeve=('C', 'c'), action=act_item),
    'adventurer-walk': dict(body=body_adventurer, sleeve=('C', 'c'), action=act_walk, walk=True),
    'builder': dict(body=body_builder, sleeve=('8', '9'), action=act_hammer, hat=hard_hat),
    'party': dict(body=body_party, sleeve=('Z', 'z'), skin_from=22, action=act_trophy, hat=bow),
    'graduate': dict(body=body_graduate, sleeve=('U', 'u'), action=act_toss, hat=mortarboard, hat_in_action=False),
}
POSES = ['idle', 'blink', 'act0', 'act1', 'happy']


def frame(spec, pose):
    g = Grid()
    back_hair(g)
    acting = pose in ('act0', 'act1')
    lift = None
    if acting and spec.get('walk'):
        lift = 'L' if pose == 'act0' else 'R'
    spec['body'](g, lift)
    hat = spec.get('hat')
    wear_hat = hat and (not acting or spec.get('hat_in_action', True))
    eyes = {'blink': 'closed', 'happy': 'happy'}.get(pose, 'open')
    head(g, eyes, bare_top=not wear_hat)
    if wear_hat:
        hat(g)
    sl, sh = spec['sleeve']
    skin_from = spec.get('skin_from', 26)
    arm_left_down(g, sl, sh, skin_from)
    if acting:
        spec['action'](g, int(pose[-1]), sl, sh)
    else:
        arm_right_down(g, sl, sh, skin_from)
    return g


if __name__ == '__main__':
    out = sys.argv[1]
    preview = '--preview' in sys.argv
    only = [a for a in sys.argv[2:] if not a.startswith('--')]
    for name, spec in SHEETS.items():
        if only and name not in only:
            continue
        frames = [frame(spec, p).image() for p in POSES]
        sheet = Image.new('RGBA', (W * len(frames), H), (0, 0, 0, 0))
        for i, f in enumerate(frames):
            sheet.paste(f, (i * W, 0))
        sheet.save(f'{out}/{name}.png', optimize=True)
        if preview:
            scale = 8
            big = Image.new('RGBA', (len(frames) * (W * scale + 16) + 16, H * scale + 16), (255, 247, 238, 255))
            for i, f in enumerate(frames):
                big.alpha_composite(f.resize((W * scale, H * scale), Image.NEAREST), (16 + i * (W * scale + 16), 8))
            big.save(f'{out}/preview-{name}.png')
        print(name, sheet.size)
