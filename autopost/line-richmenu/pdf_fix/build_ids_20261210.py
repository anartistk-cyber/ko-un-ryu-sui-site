"""2026-12-10: staff Instagram IDs in 会社案内2027 (p17 先輩キャスト3名, p18 オーナー): text + QR -> new IDs."""
import math, qrcode, pymupdf

SRC = 'cur.pdf'
OUT = 'out/fixed_ids.pdf'
FONT = 'fonts/NotoSerifJP-Reg-sub.ttf'
INK = (0.06, 0.04, 0.04)

NEW = {  # id -> url
    'ayuna': ('ayuna.ko_un_ryu_sui', 'https://instagram.com/ayuna.ko_un_ryu_sui'),
    'shion': ('shion.ko_un_ryu_sui', 'https://instagram.com/shion.ko_un_ryu_sui'),
    'moe':   ('moe.ko_un_ryu_sui',   'https://instagram.com/moe.ko_un_ryu_sui'),
    'fuji':  ('fujitsu.kazuya',      'https://instagram.com/fujitsu.kazuya'),
}

def f(v):
    s = ('%.4f' % v).rstrip('0').rstrip('.')
    return s if s not in ('', '-0') else '0'

def rrect(x, y, w, h, r):
    k = 0.5523 * r
    return (f'{f(x+r)} {f(y)} m {f(x+w-r)} {f(y)} l {f(x+w-r+k)} {f(y)} {f(x+w)} {f(y+r-k)} {f(x+w)} {f(y+r)} c '
            f'{f(x+w)} {f(y+h-r)} l {f(x+w)} {f(y+h-r+k)} {f(x+w-r+k)} {f(y+h)} {f(x+w-r)} {f(y+h)} c '
            f'{f(x+r)} {f(y+h)} l {f(x+r-k)} {f(y+h)} {f(x)} {f(y+h-r+k)} {f(x)} {f(y+h-r)} c '
            f'{f(x)} {f(y+r)} l {f(x)} {f(y+r-k)} {f(x+r-k)} {f(y)} {f(x+r)} {f(y)} c h')

def circle(cx, cy, r):
    k = 0.5523 * r
    return (f'{f(cx+r)} {f(cy)} m {f(cx+r)} {f(cy+k)} {f(cx+k)} {f(cy+r)} {f(cx)} {f(cy+r)} c '
            f'{f(cx-k)} {f(cy+r)} {f(cx-r)} {f(cy+k)} {f(cx-r)} {f(cy)} c '
            f'{f(cx-r)} {f(cy-k)} {f(cx-k)} {f(cy-r)} {f(cx)} {f(cy-r)} c '
            f'{f(cx+k)} {f(cy-r)} {f(cx+r)} {f(cy-k)} {f(cx+r)} {f(cy)} c h')

def qr_ops(url):
    """unit-square (y up) PDF operators: white card + QR (v4, EC=Q) with an Instagram-style logo in the middle."""
    q = qrcode.QRCode(version=4, error_correction=qrcode.constants.ERROR_CORRECT_Q, border=0, box_size=1)
    q.add_data(url); q.make(fit=False)
    M = q.get_matrix(); n = len(M); assert n == 33
    b = 2; T = n + 2 * b; m = 1.0 / T
    lo, hi = (n - 7) // 2, (n - 7) // 2 + 7     # cleared 7x7 centre
    ops = ['1 g', '0 0 1 1 re f', f'{INK[0]} {INK[1]} {INK[2]} rg']
    for r in range(n):
        c = 0
        while c < n:
            if M[r][c] and not (lo <= r < hi and lo <= c < hi):
                c2 = c
                while c2 + 1 < n and M[r][c2 + 1] and not (lo <= r < hi and lo <= c2 + 1 < hi):
                    c2 += 1
                x = (b + c) * m; w = (c2 - c + 1) * m
                y = 1 - (b + r + 1) * m
                ops.append(f'{f(x-0.01*m)} {f(y-0.02*m)} {f(w+0.02*m)} {f(m+0.04*m)} re')
                c = c2 + 1
            else:
                c += 1
    ops.append('f')
    # logo (white box already clear; draw glyph)
    cx = cy = 0.5
    G = 5.0 * m; sw = 0.62 * m
    ops.append(f'0.80 0.17 0.53 RG {f(sw)} w 1 J 1 j')
    ops.append(rrect(cx - G / 2, cy - G / 2, G, G, 1.45 * m) + ' S')
    ops.append(circle(cx, cy, 1.05 * m) + ' S')
    ops.append('0.80 0.17 0.53 rg ' + circle(cx + 1.42 * m, cy + 1.42 * m, 0.34 * m) + ' f')
    return '\n'.join(ops)

d = pymupdf.open(SRC)

def rep(xref, old, new, count=1):
    s = d.xref_stream(xref).decode('latin1')
    n = s.count(old)
    assert n == count, ('replace count', xref, old[:70].replace('\n', '\\n'), n)
    d.update_stream(xref, s.replace(old, new).encode('latin1'))

# ---------------- p17 (stream 445) ----------------
# old ID text
rep(445, '<0027>Tj\n/C0_5 9.197 Tf\n<002D003000380024002D00300036002500400022003A0036002F0022>Tj\n', '')   # FLOWCLOUD_AYUNA
rep(445, '<0071005000580044004D005000560045004000540049004A0050004F>Tj\n', '\n')                         # flowcloud_shion
rep(445, '<00440044005000580013001100110013>Tj\n', '\n')                                              # ccow2002
# old QR images -> new QR (unit space inside the image's own cm)
rep(445, '/Im1 Do', qr_ops(NEW['shion'][1]))   # shion  (xref 484)
rep(445, '/Im2 Do', qr_ops(NEW['moe'][1]))     # moe    (xref 485)
# ayuna: image Im7 (xref 490) under a clip rect in the 1.049-scaled space
cx0, cy0, cw, ch = 229.638, 302.771, 63.788, 64.639
side = min(cw, ch)
ay = (f'q\n1 g\n{f(cx0-0.3)} {f(cy0-0.3)} {f(cw+0.6)} {f(ch+0.6)} re f\n'
      f'q\n{f(side)} 0 0 {f(side)} {f(cx0+(cw-side)/2)} {f(cy0+(ch-side)/2)} cm\n{qr_ops(NEW["ayuna"][1])}\nQ\nQ')
rep(445, 'q\n/GS7 gs\n/RelativeColorimetric ri\n104.5323714 0 0 138.4085878 208.31215 263.4271917 cm\n/Im7 Do\nQ', ay)

# ---------------- p18 (stream 765) ----------------
rep(765, '<00470056004B004A005500540056004C0042005B0056005A0042>Tj\n', '\n')   # fujitsukazuya
rep(765, '/Im1 Do', qr_ops(NEW['fuji'][1]))                                    # owner QR (xref 774)

# drop the now-unused old QR images from the page resources (so the old URLs are no longer in the file)
for pg, keys in ((16, ('Im1', 'Im2', 'Im7')), (17, ('Im1',))):
    for k in keys:
        d.xref_set_key(d[pg].xref, f'Resources/XObject/{k}', 'null')

# ---------------- new ID text (serif, same look as before) ----------------
font = pymupdf.Font(fontfile=FONT)
def put(pg, x, ybase_pdf, text, size):
    page = d[pg]
    page.insert_text((x, 768 - ybase_pdf), text, fontsize=size, fontname='NotoSerID', fontfile=FONT, color=INK)
    return font.text_length(text, fontsize=size)
print('ayuna', put(16, 114.444, 302.596, NEW['ayuna'][0], 9.197))
print('shion', put(16, 733.4365, 427.688, NEW['shion'][0], 5.9))
print('moe',   put(16, 780.3096, 59.6372, NEW['moe'][0], 6.0))
print('fuji',  put(17, 108.8799, 106.0859, NEW['fuji'][0], 11.6692))

d.save(OUT, garbage=3, deflate=True)
print('saved', OUT)
