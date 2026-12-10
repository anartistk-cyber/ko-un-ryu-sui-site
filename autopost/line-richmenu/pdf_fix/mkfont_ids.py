import subprocess
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
CHARS='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._'
subprocess.run(['pyftsubset','/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc','--font-number=0','--text='+CHARS,'--output-file=fonts/NotoSerifJP-Reg-sub.otf','--layout-features=','--no-hinting'],check=True)
def convert(src, dst):
    f = TTFont(src)
    assert f.sfntVersion == 'OTTO'
    gs = f.getGlyphSet(); order = f.getGlyphOrder(); glyphs = {}
    for g in order:
        pen = TTGlyphPen(gs)
        gs[g].draw(Cu2QuPen(pen, 1.0, reverse_direction=True))
        glyphs[g] = pen.glyph()
    f['loca'] = newTable('loca'); f['glyf'] = glyf = newTable('glyf')
    glyf.glyphOrder = order; glyf.glyphs = glyphs
    del f['CFF ']
    if 'VORG' in f: del f['VORG']
    glyf.compile(f)
    hmtx = f['hmtx']
    for g in order:
        adv, lsb = hmtx[g]; gl = glyf[g]
        xmin = getattr(gl, 'xMin', 0) if gl.numberOfContours else 0
        hmtx[g] = (adv, xmin)
    maxp = f['maxp']; maxp.tableVersion = 0x00010000
    for a in ('maxZones','maxTwilightPoints','maxStorage','maxFunctionDefs','maxInstructionDefs','maxStackElements','maxSizeOfInstructions','maxComponentElements'):
        setattr(maxp, a, 0)
    maxp.maxZones = 1
    maxp.maxPoints = maxp.maxContours = maxp.maxCompositePoints = maxp.maxCompositeContours = maxp.maxComponentDepth = 0
    f['post'].formatType = 2.0; f['post'].extraNames = []; f['post'].mapping = {}; f['post'].glyphOrder = order
    f.sfntVersion = '\x00\x01\x00\x00'
    f.save(dst)
convert('fonts/NotoSerifJP-Reg-sub.otf','fonts/NotoSerifJP-Reg-sub.ttf')
import pymupdf
f=pymupdf.Font(fontfile='fonts/NotoSerifJP-Reg-sub.ttf')
for t,sz in (('FLOWCLOUD_AYUNA',9.197),('ayuna.ko_un_ryu_sui',9.197),('flowcloud_shion',7),('shion.ko_un_ryu_sui',7),('ccow2002',7),('moe.ko_un_ryu_sui',7),('fujitsukazuya',11.6692),('fujitsu.kazuya',11.6692)):
    print(t,sz,round(f.text_length(t,fontsize=sz),1))
