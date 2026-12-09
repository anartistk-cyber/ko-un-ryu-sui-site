"""2026-12-09 (OK 34): 固定残業 3万円(15時間) -> 4万円(24時間); 朝礼 8:40/11:15; 終礼 17:25/20:25 on top of the 12/1 version."""
import sys
sys.path.insert(0, '.')
import pymupdf

SRC = 'pdf/cur.pdf'
OUT = 'pdfedit/fixed_v2.pdf'
FB = 'fonts/NotoJP-Bold-sub.ttf'
INK = (0.137, 0.094, 0.082)
NOTE = '（※固定残業代4万円(24時間分)含む）'

d = pymupdf.open(SRC)

def rep(xref, old, new, count=1):
    s = d.xref_stream(xref).decode('latin1')
    n = s.count(old)
    assert n == count, ('replace count', xref, old[:70].replace('\n', '\\n'), n)
    d.update_stream(xref, s.replace(old, new).encode('latin1'))

# ---------- p21 (stream 798): 朝礼・終礼の時刻（同じフォントの文字番号の差し替え。数字は等幅） ----------
rep(798, '[<00010019>250 <027F>250 <001500160279027902790BC70FB1>]TJ',
         '[<00010019>250 <027F>250 <001500110279027902790BC70FB1>]TJ')          # 8：45 -> 8：40
rep(798, '[<00120012>250 <027F>250 <001500160279027902790BC70FB1>]TJ',
         '[<00120012>250 <027F>250 <001200160279027902790BC70FB1>]TJ')          # 11：45 -> 11：15
rep(798, '[<00120018>250 <027F>250 <00140011027900010279000109340FB100070B4006C8>]TJ',
         '[<00120018>250 <027F>250 <00130016027900010279000109340FB100070B4006C8>]TJ')  # 17：30 -> 17：25
rep(798, '[<00130011>250 <027F>250 <001400110279000102790001000109340FB100070B4006C8>]TJ',
         '[<00130011>250 <027F>250 <001300160279000102790001000109340FB100070B4006C8>]TJ')  # 20：30 -> 20：25
# ---------- p21: ●固定残業15時間/月 -> 24時間/月（'2','4' は C0_2 の部分集合にある） ----------
rep(798, '/C0_2 17.059 Tf\n<0012>Tj\n/C0_3 17.059 Tf\n<0016>Tj\n/C0_1 17.059 Tf\n<08CC0612',
         '/C0_2 17.059 Tf\n<0013>Tj\n<0015>Tj\n/C0_1 17.059 Tf\n<08CC0612')

# ---------- p22 (stream 812): FAQ ----------
rep(812, '<0019001B00150016>229.9', '<0019001B00150011>229.9')                  # 8:45 -> 8:40
rep(812, '<00120012001B00150016>60', '<00120012001B00120016>60')                # 11:45 -> 11:15
rep(812, '/C0_3 9 Tf\n-1.251 Tc 2 Tr 0 -11.841 TD\n<0012>Tj\n/C0_1 9 Tf\n<0016>Tj\n/C0_0 8.935 Tf',
         '/C0_3 9 Tf\n-1.251 Tc 2 Tr 0 -11.841 TD\n<0013>Tj\n<0015>Tj\n/C0_0 8.935 Tf')  # 15 -> 24 時間

# ---------- 4 notes: clear the old overlay streams, draw the new one ----------
for x in (915, 916, 917, 918):
    s = d.xref_stream(x)
    assert b'NotoB' in s and b'0057001000430044' in s, x
    d.update_stream(x, b'\n')

fb = pymupdf.Font(fontfile=FB)
def put(page, x, y, text, size, align='left'):
    w = fb.text_length(text, fontsize=size)
    if align == 'center':
        x = x - w / 2
    page.insert_text((x, y), text, fontsize=size, fontname='NotoB2', fontfile=FB, color=INK)
    return w
print('w12', put(d[11], 297.5, 142.0, NOTE, 9.0))
print('w15', put(d[14], 707.0, 453.5, NOTE, 7.6, 'center'))
# p19: same left x as before (433.0982)
print('w19', put(d[18], 433.0982, 156.0, NOTE, 12.5))
print('w22', put(d[21], 260.3, 321.0, NOTE, 7.0, 'center'))

d.save(OUT, garbage=3, deflate=True)
print('saved', OUT)
