"""Pixel-art chibi sprite builder for the portfolio.

One character (shared head, hair and face) with a body per outfit.
Each outfit becomes a sprite sheet of 32x37 frames, left to right:
    idle, blink, action frame 0, action frame 1, happy

Usage:
    python3 tools/chibi.py assets/img/chibi          # writes <outfit>.png
    python3 tools/chibi.py assets/img/chibi --preview # also writes preview-<outfit>.png (8x)
"""
from PIL import Image

W, H = 32, 37
PAL = {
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
    'J': '#9a6446',  # leather jacket
    'j': '#744631',
    'L': '#c48d66',
    'T': '#2f2838',  # black top
    'N': '#ffd45c',  # necklace
    'P': '#6b7fc4',  # jeans
    'p': '#5468a8',
    'O': '#ffffff',  # sneakers
    'o': '#d8d0e6',
}

class Grid:
    def __init__(self):
        self.g = [['.'] * W for _ in range(H)]
    def p(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.g[y][x] = c
    def row(self, y, x0, txt):
        for i, c in enumerate(txt):
            if c != ' ':
                self.p(x0 + i, y, c)
    def image(self, pal=PAL):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        for y in range(H):
            for x in range(W):
                c = self.g[y][x]
                if c != '.':
                    hx = pal[c]
                    im.putpixel((x, y), tuple(int(hx[i:i + 2], 16) for i in (1, 3, 5)) + (255,))
        return im

def back_hair(g):
    for y in range(9, 23):
        g.row(y, 4, 'K' + 'H' * 22 + 'K')
    for y in range(23, 27):
        g.row(y, 3, 'K' + 'H' * 24 + 'K')
    g.row(27, 3, 'KHHHK' + ' ' * 16 + 'KHHHK')
    g.row(28, 3, 'K K K' + ' ' * 16 + 'K K K')
    g.row(28, 4, 'H H'); g.row(28, 25, 'H H')
    g.row(29, 4, 'K K' + ' ' * 18 + 'K K')

def head(g, eyes='open'):
    top = {
        1: '........KKKKKKKK........',
        2: '......KKHHHHHHHHKK......',
        3: '.....KHHHHHHHHHHHHK.....',
        4: '....KHHHHHHHHHHHHHHK....',
        5: '...KHHHHHHHHHHHHHHHHK...',
        6: '..KHHHHHHHHHHHHHHHHHHK..',
        7: '.KHHHHHHHHHHHHHHHHHHHHK.',
        8: 'KHHHHHHHHHHHHHHHHHHHHHHK',
        9: 'KHHHHHHHHHHHHHHHHHHHHHHK',
    }
    for y, txt in top.items():
        g.row(y, 4, txt.replace('.', ' '))
    # shine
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
    blank = 'SSSSSSSSSSSSSSSSSS'
    if eyes == 'closed':
        face[12] = face[13] = face[15] = blank
        face[14] = 'SSEEESSSSSSSSEEESS'
    if eyes == 'happy':
        face[12] = face[15] = blank
        face[13] = 'SSSEESSSSSSSSEESSS'
        face[14] = 'SSESSESSSSSSESSESS'
    for y, txt in face.items():
        g.row(y, 4, 'KHH' + txt + 'HHK')

def body_jacket(g):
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
    legs = {
        27: 'KPPPPPPPPPPK',
        28: 'KPPPPppPPPPK',
        29: 'KPPPPKKPPPPK',
        30: 'KpPPPKKPPPpK',
        31: 'KpPPPKKPPPpK',
        32: 'KPPPPKKPPPPK',
        33: 'KOOOOKKOOOOK',
        34: 'KoooKK KKoooK',
        35: 'KKKKK   KKKKK',
    }
    for y, txt in legs.items():
        g.row(y, 10, txt)
    g.row(34, 10, 'KoooK  KoooK')
    g.row(35, 10, 'KKKKK  KKKKK')

def arm_left_down(g, sleeve='J', shade='j'):
    g.row(19, 7, 'KK')
    for y in range(20, 26):
        g.row(y, 6, 'K' + sleeve + shade)
    g.row(26, 6, 'KSS')
    g.row(27, 7, 'KK')

def arm_right_down(g, sleeve='J', shade='j'):
    g.row(19, 23, 'KK')
    for y in range(20, 26):
        g.row(y, 23, shade + sleeve + 'K')
    g.row(26, 23, 'SSK')
    g.row(27, 23, 'KK')

def arm_right_wave(g, frame, sleeve='J', shade='j'):
    # upper arm reaches out from the shoulder, forearm rises beside the head
    g.row(18, 23, 'KKKK')
    g.row(19, 23, sleeve * 4 + 'K')
    g.row(20, 23, shade * 3 + 'KK')
    g.row(21, 23, 'KKK')
    if frame == 0:
        for y in (15, 16, 17, 18):
            g.row(y, 26, 'K' + sleeve + shade + 'K')
        g.row(19, 26, sleeve + sleeve + shade + 'K')
        g.row(14, 26, 'KSSK')
        g.row(13, 25, 'KSSSSK')
        g.row(12, 25, 'KSSSSK')
        g.row(11, 26, 'KKKK')
    else:
        g.row(18, 26, 'K' + sleeve + shade + 'K')
        g.row(17, 27, 'K' + sleeve + shade + 'K')
        g.row(16, 27, 'K' + sleeve + shade + 'K')
        g.row(19, 26, sleeve + sleeve + shade + 'K')
        g.row(15, 27, 'KSSK')
        g.row(14, 27, 'KSSSSK')
        g.row(13, 27, 'KSSSSK')
        g.row(12, 28, 'KKKK')

def frame(outfit, pose):
    g = Grid()
    back_hair(g)
    outfit['body'](g)
    eyes = {'blink': 'closed', 'happy': 'happy'}.get(pose, 'open')
    head(g, eyes)
    sl, sh = outfit.get('sleeve', ('J', 'j'))
    arm_left_down(g, sl, sh)
    if pose in ('act0', 'act1'):
        outfit['action'](g, int(pose[-1]), sl, sh)
    else:
        arm_right_down(g, sl, sh)
    return g

OUTFITS = {
    'jacket': {'body': body_jacket, 'sleeve': ('J', 'j'), 'action': arm_right_wave},
}
POSES = ['idle', 'blink', 'act0', 'act1', 'happy']

if __name__ == '__main__':
    import sys
    out = sys.argv[1]
    preview = '--preview' in sys.argv
    for name, outfit in OUTFITS.items():
        frames = [frame(outfit, p).image() for p in POSES]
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
