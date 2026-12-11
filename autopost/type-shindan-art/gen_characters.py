import math,os,sys,random
# 美容師タイプ診断 キャラクター v5（「派手め・動き」版）
#  v4（2頭身）からの変更点：うでを見えるポーズに（万歳・かかげる）／うしろに色つきバースト／紙ふぶき・キラキラ・ハートを増やす／
#  サイト用は CSS で動く（ぴょん跳ね・まばたき・首ふり・うで振り・キラキラ点滅・タイプ別の小物の動き）。
#  出力（このファイルと同じフォルダに書く）：
#    <k>.svg         動く版（ステッカー＋バースト＋紙ふぶき＋CSSアニメ）… 診断ページ・タイプ一覧で使う
#    <k>_static.svg  止まり絵（同じ絵・アニメ無し・影無し）… OG画像・シェア画像・PNG書き出し用
#    <k>_sticker.svg キャラだけ（バースト・紙ふぶき無し）にステッカーのふち … 横一列の帯（make-strip.cjs）用
#    <k>_plain.svg   ふち無し・バースト無し … グッズ・名刺用
#  使い方：python3 autopost/type-shindan-art/gen_characters.py   （絵を直したら gen_types_hub.py → gen_inline_imgs.py → gen_share_pages.py の順に作り直す）
#  戻し方：git で v4 以前（gen_characters.py と各 .svg）に戻す。
NAVY='#15243b'; SKIN='#ffd9b0'; WHITE='#ffffff'; EYE='#2a1f3d'; BROW='#5b3b2e'
SB=0.78; SH=1.2; SP=0.92; DYH=28; OUT=0.92
SHR=(238,322); SHL=(162,322)   # かた（根っこ座標）
GRP_TR_NONE=('bg','n','ar','al','ah','alh')
class C:
    def __init__(s,burst='#e4dcff',bd=1.5,tilt=0):
        s.e=[]; s.cur='b'; s.arms={}; s.burst=burst; s.bd=bd; s.tilt=tilt
    def g(s,name): s.cur=name; return s
    def add(s,tag,fill,sw=10,stroke=NAVY,**a):
        a.setdefault('_g',s.cur)
        s.e.append((tag,fill,sw,stroke,a)); return s
    def path(s,d,fill,sw=10,stroke=NAVY,**a): return s.add('path',fill,sw,stroke,d=d,**a)
    def circ(s,cx,cy,r,fill,sw=10,stroke=NAVY,**a): return s.add('circle',fill,sw,stroke,cx=cx,cy=cy,r=r,**a)
    def ell(s,cx,cy,rx,ry,fill,sw=10,stroke=NAVY,rot=0,**a):
        if rot: a['transform']=f'rotate({rot} {cx} {cy})'
        return s.add('ellipse',fill,sw,stroke,cx=cx,cy=cy,rx=rx,ry=ry,**a)
    def rect(s,x,y,w,h,r,fill,sw=10,stroke=NAVY,rot=0,**a):
        if rot: a['transform']=f'rotate({rot} {x+w/2} {y+h/2})'
        return s.add('rect',fill,sw,stroke,x=x,y=y,width=w,height=h,rx=r,**a)
    def line(s,x1,y1,x2,y2,col,w=12,ex=18,**kw):   # 太い線＋ふち
        s.path(f'M{x1},{y1} L{x2},{y2}','none',w+ex,NAVY,**kw)
        a={'d':f'M{x1},{y1} L{x2},{y2}','_inner':1,'_g':s.cur}; a.update({k:v for k,v in kw.items() if k=='_w'})
        s.e.append(('path','none',w,col,a)); return s
    def shift(s,start,dx):
        for i in range(start,len(s.e)):
            t,f,w,st,a=s.e[i]; a=dict(a); a['transform']=f'translate({dx},0) '+a.get('transform',''); s.e[i]=(t,f,w,st,a)
        return s
    # ---- うで・ポーズ ----
    def pose(s,side,H,cl,grip=None,rot=0,prop=False,hand='top',w=26,r=15,sp=1.0):
        S=SHR if side=='R' else SHL
        s.arms[side]=dict(S=S,H=H,grip=grip,rot=rot,prop=prop,hand=hand,sp=sp)
        ga,gh=('ar','ah') if side=='R' else ('al','alh')
        cur=s.cur
        s.cur=ga
        dx,dy=H[0]-S[0],H[1]-S[1]; Ln=math.hypot(dx,dy); nx,ny=-dy/Ln,dx/Ln
        if ny<0: nx,ny=-nx,-ny
        qx,qy=(S[0]+H[0])/2+nx*Ln*.2,(S[1]+H[1])/2+ny*Ln*.2
        dd=f'M{S[0]},{S[1]} Q{qx:.1f},{qy:.1f} {H[0]},{H[1]}'
        s.path(dd,'none',w+10,NAVY); s.e.append(('path','none',w,cl,{'d':dd,'_inner':1,'_g':ga}))
        hg=gh if hand=='top' else ga
        s.cur=hg; s.circ(H[0],H[1],r,SKIN,8); s.ell(H[0]-6,H[1]-6,4.5,3,WHITE,0,'none',opacity='.55')
        s.cur=cur
        return s
    def tr(s,grp):
        if grp in GRP_TR_NONE: return ''
        if grp in ('h','hb'): return f'translate(0 {DYH}) translate(200 272) rotate({s.tilt}) scale({SH}) translate(-200 -272)'
        if grp=='b': return f'translate(200 420) scale({SB}) translate(-200 -420)'
        if grp in ('p','pl'):
            a=s.arms.get('R' if grp=='p' else 'L')
            if not a or not a['prop']: return ''
            hx,hy=a['H']; gx,gy=a['grip']
            return f'translate({hx} {hy}) rotate({a["rot"]}) scale({a["sp"]}) translate({-gx} {-gy})'
        return ''
    def _svg_grp(s,pass_,grp,anim):
        out=[]; cur=None
        for tag,fill,sw,stroke,a in s.e:
            if a.get('_g','b')!=grp: continue
            a=dict(a); a.pop('_g',None); inner=a.pop('_inner',0); deco=a.pop('_deco',0); bw=a.pop('_bw',30); w=a.pop('_w',None)
            if pass_=='border':
                if inner or deco or stroke=='none': continue
                f='none' if fill=='none' else WHITE; st=WHITE; wd=sw+bw
            else: f,st,wd=fill,stroke,sw
            at=' '.join(f'{k.replace("_","-")}="{v}"' for k,v in a.items())
            el=f'<{tag} {at} fill="{f}" stroke="{st}" stroke-width="{wd}"/>'
            if anim and w!=cur:
                if cur: out.append('</g>')
                if w:
                    cls,ox,oy,d=w; stl=f'transform-origin:{ox}px {oy}px'+(f';animation-delay:{d}s' if d else '')
                    out.append(f'<g class="{cls}" style="{stl}">')
                cur=w
            out.append(el)
        if anim and cur: out.append('</g>')
        return '\n'.join(out)
    def svg(s,pass_,anim=True,bg=True):
        res=[]
        def wrapT(grp):
            inner=s._svg_grp(pass_,grp,anim)
            if not inner: return ''
            if anim and grp in ('hb','h'): inner=f'<g class="hd" style="transform-origin:200px 268px">{inner}</g>'
            t=s.tr(grp)
            return f'<g transform="{t}">{inner}</g>' if t else f'<g>{inner}</g>'
        for grp in ('bg','hb','b','h','n'):
            if grp=='bg' and not bg: continue
            res.append(wrapT(grp))
        for side in 'RL':
            a=s.arms.get(side)
            if not a: continue
            ga,gp,gh=('ar','p','ah') if side=='R' else ('al','pl','alh')
            inner=wrapT(ga)+wrapT(gp)+wrapT(gh)
            if not inner: continue
            if anim: inner=f'<g class="arm{side}" style="transform-origin:{a["S"][0]}px {a["S"][1]}px">{inner}</g>'
            res.append(inner)
        return '\n'.join(r for r in res if r)
def star(cx,cy,R,r,n=5,rot=-90):
    p=[]
    for i in range(n*2):
        a=math.radians(rot+i*180/n); q=R if i%2==0 else r
        p.append(f'{cx+q*math.cos(a):.1f},{cy+q*math.sin(a):.1f}')
    return 'M'+' L'.join(p)+'Z'
HAIRCAP='M90,178 C84,40 316,40 310,178 C296,146 268,128 236,130 C222,152 184,154 168,130 C138,126 106,144 90,178Z'
# ---------- 可愛さの部品 ----------
def sparkle(c,cx,cy,r,col='#ffe27a',d=0):
    dd=(f'M{cx},{cy-r} Q{cx+r*.18},{cy-r*.18} {cx+r},{cy} Q{cx+r*.18},{cy+r*.18} {cx},{cy+r} '
        f'Q{cx-r*.18},{cy+r*.18} {cx-r},{cy} Q{cx-r*.18},{cy-r*.18} {cx},{cy-r}Z')
    c.path(dd,col,5,NAVY,_bw=14,_w=('tw',cx,cy,d))
def heart(c,cx,cy,r,col='#ff6f9c',d=0,cls='beat'):
    dd=(f'M{cx},{cy+r} C{cx-r*1.7},{cy-r*.2} {cx-r*.7},{cy-r*1.3} {cx},{cy-r*.35} '
        f'C{cx+r*.7},{cy-r*1.3} {cx+r*1.7},{cy-r*.2} {cx},{cy+r}Z')
    c.path(dd,col,5,NAVY,_bw=14,_w=(cls,cx,cy,d))
def bow(c,col,x=200,y=309,dark=None,k=1.25):
    c.g('n')
    c.path(f'M{x-4*k},{y} L{x-32*k},{y-15*k} Q{x-38*k},{y} {x-32*k},{y+15*k}Z',col,6,_bw=18)
    c.path(f'M{x+4*k},{y} L{x+32*k},{y-15*k} Q{x+38*k},{y} {x+32*k},{y+15*k}Z',col,6,_bw=18)
    c.circ(x,y,8*k,col,6,_bw=18)
    c.path(f'M{x-24*k},{y-5*k} Q{x-17*k},{y-3*k} {x-12*k},{y-3*k}','none',4,WHITE,_deco=1,opacity='.7')
    c.g('h')
def shine(c,d,w=9,op='.75'):
    c.path(d,'none',w,WHITE,_deco=1,opacity=op)
def base(c,cl,cld,pants='#3b4760',shoe='#7a4a24',hair=None,hairpath=HAIRCAP):
    c.g('b')
    # 脚・くつ
    c.rect(160,352,34,62,14,pants); c.rect(206,352,34,62,14,pants)
    c.ell(172,418,30,16,shoe); c.ell(228,418,30,16,shoe)
    c.ell(160,414,9,4,'#ffffff',0,'none',opacity='.35'); c.ell(216,414,9,4,'#ffffff',0,'none',opacity='.35')
    # からだ・エプロン
    c.rect(142,262,116,112,34,cl)
    c.rect(166,286,68,88,14,WHITE,8)
    c.rect(180,326,40,30,8,'#e6ebf1',6)
    # 顔
    c.g('h')
    c.ell(200,172,110,100,SKIN)
    if hair: c.path(hairpath,hair)
def eye(c,x,iris,kind='round',y=194,girl=True):
    side=-1 if x<200 else 1
    if kind=='happy':   # にっこり目（^ ^）
        c.path(f'M{x-17},{y+8} Q{x},{y-17} {x+17},{y+8}','none',8,NAVY,_deco=1); return
    w=('eye',x,y+6,0)
    c.ell(x,y,18,24,EYE,0,'none',_w=w)
    c.ell(x,y+9,13,12,iris,0,'none',_w=w)
    c.circ(x-6,y-9,7.6,WHITE,0,'none',_w=w); c.circ(x+7,y+10,3.6,WHITE,0,'none',_w=w)
    if girl: c.path(f'M{x+side*15},{y-14} l{side*9},-7','none',5,NAVY,_deco=1,_w=w)
def mouth(c,kind='cat'):
    if kind=='cat':    c.path('M184,231 Q192,242 200,232 Q208,242 216,231','none',6,NAVY,_deco=1)
    elif kind=='smile':c.path('M186,230 Q200,247 214,230','none',6,NAVY,_deco=1)
    elif kind=='tiny': c.path('M190,229 Q200,247 210,229Z','#c8404f',5,NAVY,_deco=1)
    elif kind=='open':
        c.path('M181,227 Q200,260 219,227Z','#c8404f',6,NAVY,_deco=1); c.ell(200,239,9,5,'#ff8fa0',0,'none')
    elif kind=='grin':
        c.path('M182,227 Q200,254 218,227Z',WHITE,6,NAVY,_deco=1); c.path('M184,229 L216,229','none',3,'#c9d3dc',_deco=1)
def cheeks(c,strong=False):
    for x in (118,282):
        c.ell(x,230,21,12,'#ff8fa3',0,'none',opacity='.85' if strong else '.7')
        c.path(f'M{x-10},{232} l5,-9 M{x},{233} l5,-9 M{x+10},{232} l5,-9','none',3.5,'#ff5f84',_deco=1,opacity='.75')
def brows(c,col=BROW,tilt=0,y=159):
    for x,s in ((156,-1),(244,1)):
        c.path(f'M{x-15},{y+tilt*s*-1} Q{x},{y-8} {x+15},{y+tilt*s}','none',6,col,_deco=1)
def face(c,iris,mouth_kind='cat',eyes='round',wink=False,brow=None,strong_cheeks=False,girl=True):
    for i,x in enumerate((156,244)):
        k=eyes
        if wink and x>200: k='happy'
        eye(c,x,iris,k,girl=girl)
    cheeks(c,strong_cheeks); mouth(c,mouth_kind)
    if brow is not None: brows(c,tilt=brow)
# ---------- 背景（バースト・紙ふぶき） ----------
CONF_COLS=['#ff6f9c','#ffd23f','#5ed16a','#4a8fd6','#b58cf0','#ff9a3c']
SPOTS=[(18,108),(44,22),(122,-66),(282,-64),(392,-8),(432,138),(8,318),(436,352),(34,392),(406,396)]
def backdrop(c,k,cols=None):
    c.g('bg')
    c.path(star(200,186,226,178,n=16),c.burst,10,WHITE,_bw=14,_w=('spin',200,186,0))
    rnd=random.Random(k); cols=cols or CONF_COLS
    for i,(x,y) in enumerate(SPOTS):
        x+=rnd.randint(-8,8); y+=rnd.randint(-8,8); col=cols[(i+rnd.randint(0,5))%len(cols)]; d=round(rnd.random()*1.8,2)
        kind=('r','d','t')[i%3]
        if kind=='r': c.rect(x-9,y-4,18,8,3,col,3,NAVY,rot=rnd.randint(-60,60),_bw=10,_w=('fl',x,y,d))
        elif kind=='d': c.circ(x,y,6,col,3,NAVY,_bw=10,_w=('fl',x,y,d))
        else: c.path(star(x,y,11,5),col,3,NAVY,_bw=10,_w=('tw',x,y,d))
    c.g('b')
# ---------- 8キャラ ----------
def creator():
    c=C('#e6dcff',1.5,-3); backdrop(c,'creator'); base(c,'#e9a514','#b97c08',hair='#d9662b'); face(c,'#7b5cd6','tiny')
    c.g('hb'); c.ell(88,150,22,30,'#d9662b',rot=20); c.ell(312,150,22,30,'#d9662b',rot=-20); c.g('h')
    c.path('M112,84 L190,-36 Q212,-64 256,-46 Q228,-36 234,-10 L288,84 Z','#3b3f8f')
    c.ell(200,90,142,28,'#3b3f8f'); c.path('M122,74 Q200,98 278,74 L270,56 Q200,78 130,56Z','#ffd23f',7)
    c.path(star(196,10,20,8),'#ffd23f',6,_w=('tw',196,10,.3))
    shine(c,'M160,22 Q176,-8 198,-26',8,'.35')
    sparkle(c,50,112,16); sparkle(c,354,76,12,'#ffb3d1',.5); sparkle(c,66,236,10,'#bfe9ff',1)
    bow(c,'#6a4fb3')
    c.pose('R',(356,258),'#e9a514',grip=(322,330),rot=10,prop=True,hand='top')
    c.g('p'); c.line(318,356,336,238,'#a66a2c',12); c.path(star(340,196,46,20),'#ffd23f',_w=('beat',340,196,0))
    sparkle(c,388,150,11,'#fff0a0',.2); sparkle(c,288,176,8,'#ffb3d1',.8); sparkle(c,384,236,7,'#bfe9ff',1.2)
    c.pose('L',(40,262),'#e9a514',hand='top')
    return c
def innovator():
    c=C('#cdf4e8',1.3,3); backdrop(c,'innovator'); base(c,'#58b368','#3d8a4c',hair='#2f8f88'); face(c,'#22a89a','open',brow=-3,girl=False)
    c.path('M96,112 L112,48 L140,86 L160,26 L190,78 L214,20 L236,80 L262,34 L276,90 L300,58 L304,116 Q200,60 96,112Z','#2f8f88')
    shine(c,'M124,86 L138,60',8,'.5'); shine(c,'M196,62 L210,38',8,'.45')
    c.path('M92,128 Q200,92 308,128 L306,150 Q200,116 94,150Z','#3a3f55',8)
    c.circ(160,128,30,'#7fe3ff'); c.circ(240,128,30,'#7fe3ff'); c.path('M146,118 Q156,108 168,112','none',6,WHITE,_deco=1); c.path('M226,118 Q236,108 248,112','none',6,WHITE,_deco=1)
    c.circ(170,138,5,WHITE,0,'none',opacity='.8'); c.circ(250,138,5,WHITE,0,'none',opacity='.8')
    c.rect(100,214,34,16,5,'#f6e3c2',5,rot=-28)
    sparkle(c,58,120,14,'#b6ffcf'); sparkle(c,342,62,12,'#ffe27a',.6); sparkle(c,46,236,9,'#bfe9ff',1.1)
    bow(c,'#ff7f50')
    c.pose('R',(354,268),'#58b368',grip=(296,350),rot=12,prop=True,hand='top')
    c.g('p')
    c.path('M300,236 L300,278 L270,330 Q262,356 290,360 L340,360 Q368,356 360,330 L330,278 L330,236Z','#e3f6fc',_w=('slosh',315,360,0))
    c.path('M282,312 L348,312 L358,332 Q364,352 340,354 L290,354 Q266,352 272,332Z','#5ed16a',0,'none',_w=('slosh',315,360,0))
    c.rect(292,226,46,14,6,'#9fb0c3',8)
    c.circ(322,196,9,'#5ed16a',6,_w=('rise',322,196,0)); c.circ(344,168,6,'#5ed16a',5,_w=('rise',344,168,.7)); c.circ(306,178,5,'#b6ffcf',4,_w=('rise',306,178,1.4))
    sparkle(c,380,246,10,'#fff0a0',.4)
    c.pose('L',(40,270),'#58b368',hand='top')
    return c
def artist():
    c=C('#ffdcd2',1.7,-4); backdrop(c,'artist'); c.g('hb'); c.rect(84,120,232,230,70,'#8a5a2b'); base(c,'#8a5fc0','#68439a',hair='#8a5a2b'); face(c,'#a66a3c','cat',brow=-2)
    c.ell(196,76,118,46,'#d9553f',rot=-8); c.circ(206,30,12,'#d9553f',8,_w=('tw',206,30,.2))
    shine(c,'M110,80 Q140,58 180,52',8,'.45')
    c.circ(262,232,9,'#4a8fd6',0,'none'); c.circ(272,222,4.5,'#4a8fd6',0,'none')
    sparkle(c,352,100,13,'#ffb3d1'); sparkle(c,52,92,11,'#ffe27a',.7); heart(c,356,236,8,'#ff9fb8',.4)
    bow(c,'#ffd23f')
    c.pose('R',(356,262),'#8a5fc0',grip=(313,334),rot=16,prop=True,hand='top')
    c.pose('L',(54,306),'#8a5fc0',grip=(112,352),rot=-8,prop=True,hand='top')
    c.g('p'); c.line(310,360,328,236,'#c98f4e',12); c.path('M318,236 L338,238 L338,206 Q330,176 322,206Z','#e23c3c',8); c.rect(316,226,24,16,4,'#c9d3dc',7)
    c.circ(334,150,6,'#e23c3c',3,_w=('drip',334,150,0)); c.circ(348,132,4.5,'#4a8fd6',3,_w=('drip',348,132,.9)); sparkle(c,380,170,9,'#fff0a0',.3)
    c.g('pl'); c.ell(92,354,44,32,'#f1dfb5',rot=-12); c.circ(74,346,7,'#e23c3c',0,'none',_w=('tw',74,346,0)); c.circ(94,340,7,'#2f6fb0',0,'none',_w=('tw',94,340,.5)); c.circ(112,352,7,'#e9a514',0,'none',_w=('tw',112,352,1)); c.circ(90,366,7,'#2f8f83',0,'none',_w=('tw',90,366,1.5))
    return c
def meister():
    c=C('#d3e6ff',1.4,3); backdrop(c,'meister'); base(c,'#2f6fb0','#1f4f85',hair='#2a3b57'); face(c,'#3a78c4','smile',brow=5,girl=False)
    c.path('M92,116 Q200,74 308,116 L306,142 Q200,102 94,142Z',WHITE,8)
    c.path('M96,124 L62,150 L80,160Z',WHITE,8,_w=('sway',96,128,0)); c.path('M96,132 L58,176 L84,176Z',WHITE,8,_w=('sway',96,132,.2))
    c.circ(200,102,13,'#e23c3c',6)
    sparkle(c,352,112,13); sparkle(c,54,230,10,'#bfe9ff',.8)
    bow(c,'#e9a514')
    c.pose('R',(354,262),'#2f6fb0',grip=(331,336),rot=14,prop=True,hand='under')
    c.pose('L',(40,264),'#2f6fb0',hand='top')
    c.g('p')
    c.path('M322,306 L304,178 Q314,168 324,186 L340,300Z','#e3e9ef',8,_w=('snipA',330,304,0)); c.path('M338,306 L358,178 Q348,168 338,186 L320,300Z','#c3ccd6',8,_w=('snipB',330,304,0))
    c.circ(330,304,7,'#8a8f98',5)
    c.circ(310,340,20,'none',26,_w=('snipB',330,304,0)); c.circ(310,340,20,'none',10,'#e9a514',_inner=1,_w=('snipB',330,304,0))
    c.circ(352,340,20,'none',26,_w=('snipA',330,304,0)); c.circ(352,340,20,'none',10,'#e9a514',_inner=1,_w=('snipA',330,304,0))
    c.path('M376,196 l10,-18 M386,210 l16,-8','none',6,WHITE,_deco=1,_w=('pulse',380,196,0)); c.path('M284,186 l-10,-18 M278,206 l-16,-8','none',6,WHITE,_deco=1,_w=('pulse',280,196,.3))
    sparkle(c,396,150,10,'#fff0a0',.5)
    return c
def entertainer():
    c=C('#ffd8ea',1.2,-4); backdrop(c,'entertainer'); c.g('hb'); c.circ(112,70,44,'#f08a3c',_w=('sway2',112,100,0)); c.circ(288,70,44,'#f08a3c',_w=('sway2',288,100,.1)); base(c,'#ff7fb0','#d9558a',hair='#f08a3c'); face(c,'#f0803c','open',eyes='happy',strong_cheeks=True)
    c.path('M98,60 Q108,46 122,50','none',7,WHITE,_deco=1); c.path('M274,60 Q284,46 298,50','none',7,WHITE,_deco=1)
    shine(c,'M128,120 Q140,100 170,94',8,'.6')
    heart(c,48,164,13); sparkle(c,354,100,12,'#bfe9ff',.5); sparkle(c,60,250,10,'#ffe27a',1)
    bow(c,'#ffd23f')
    c.pose('R',(362,274),'#ff7fb0',grip=(306,328),rot=24,prop=True,hand='top')
    c.pose('L',(36,250),'#ff7fb0',hand='top')
    c.g('bg'); c.path('M366,100 L366,44 L398,36 L398,92','none',9,_w=('rise',380,70,0)); c.ell(354,102,15,11,'#e23c8a',8,rot=-20,_w=('rise',380,70,0)); c.ell(386,94,15,11,'#e23c8a',8,rot=-20,_w=('rise',380,70,0))
    c.g('p'); c.line(300,360,312,296,'#3a3f55',14); c.circ(316,266,28,'#dfe6ee'); c.path('M298,258 Q316,246 334,258','none',5,'#8a8f98',_deco=1); c.path('M296,272 Q316,262 336,272','none',5,'#8a8f98',_deco=1)
    c.path('M352,236 Q372,266 352,296','none',6,NAVY,_deco=1,_w=('wv',352,266,0)); c.path('M368,226 Q396,266 368,306','none',6,NAVY,_deco=1,_w=('wv',368,266,.35))
    return c
def producer():
    c=C('#ffe6bd',1.35,3); backdrop(c,'producer'); c.g('hb'); c.ell(72,196,36,66,'#6b4423',rot=14,_w=('sway',98,150,0)); base(c,'#d9553f','#a83a28',hair='#6b4423'); face(c,'#b5502f','grin',wink=True,brow=4,strong_cheeks=True)
    c.circ(98,140,13,'#ffd23f',7)
    shine(c,'M128,120 Q140,100 170,94',8,'.55')
    sparkle(c,352,60,12); sparkle(c,48,100,11,'#ffb3d1',.6); heart(c,356,236,8,'#ff9fb8',.9)
    bow(c,'#ffd23f')
    c.pose('R',(358,268),'#d9553f',grip=(304,320),rot=6,prop=True,hand='top',sp=.9)
    c.pose('L',(38,256),'#d9553f',hand='top')
    c.g('p'); c.line(304,362,304,96,'#9aa3ad',12); c.circ(304,90,11,'#ffd23f',7,_w=('tw',304,90,0))
    c.path('M312,104 L396,116 L368,146 L396,178 L312,186Z','#e23c3c',_w=('wave',312,145,0)); c.path(star(342,145,17,7),'#ffd23f',0,'none',_w=('wave',312,145,0))
    return c
def partner():
    c=C('#e6dcf7',1.6,-3); backdrop(c,'partner'); c.g('hb'); c.ell(200,196,128,112,'#7a56a0'); c.circ(200,42,44,'#7a56a0'); base(c,'#2f8f83','#1f6b62',hair='#7a56a0'); face(c,'#8a5fc0','smile',eyes='happy',strong_cheeks=True)
    c.rect(166,74,68,18,9,'#ff6f9c',7)
    shine(c,'M128,122 Q140,102 170,96',8,'.55'); shine(c,'M182,26 Q192,16 206,16',7,'.6')
    heart(c,52,150,12,'#ffb3d1',.3); heart(c,352,92,10,'#ff6f9c',.8); sparkle(c,58,254,10,'#fff0a0',.5)
    bow(c,'#ff6f9c')
    c.pose('R',(358,262),'#2f8f83',grip=(324,336),rot=16,prop=True,hand='top')
    c.pose('L',(38,270),'#2f8f83',hand='top')
    c.g('p'); c.line(320,362,334,262,'#f4e9c8',12)
    c.path('M338,250 C280,206 304,150 338,182 C372,150 396,206 338,250Z','#ff6f9c',_w=('beat',338,200,0)); c.path('M316,186 Q322,176 332,180','none',7,WHITE,_deco=1,_w=('beat',338,200,0))
    heart(c,392,150,7,'#ffb3d1',0,'rise'); heart(c,290,132,6,'#ff9fb8',.9,'rise'); heart(c,402,214,5,'#ff6f9c',1.6,'rise')
    return c
def advisor():
    c=C('#dde5f6',1.8,-3); backdrop(c,'advisor'); c.g('hb'); c.ell(200,190,126,112,'#9aa6ba'); base(c,'#4a5fa8','#34457f',hair='#9aa6ba',hairpath='M90,178 C84,40 316,40 310,178 C300,150 280,134 252,130 Q200,150 148,130 C120,134 100,150 90,178Z'); face(c,'#4a5fa8','cat',brow=-3)
    shine(c,'M128,120 Q140,100 170,94',8,'.6')
    c.circ(156,194,34,'none',7,'#d4930c'); c.circ(244,194,34,'none',7,'#d4930c'); c.path('M190,190 Q200,184 210,190','none',7,'#d4930c')
    c.path('M136,176 Q144,164 158,162','none',6,WHITE,_deco=1,opacity='.8'); c.path('M224,176 Q232,164 246,162','none',6,WHITE,_deco=1,opacity='.8')
    sparkle(c,352,100,13,'#bfe9ff'); sparkle(c,54,110,11,'#ffe27a',.6); heart(c,50,236,8,'#ffb3d1',.9)
    bow(c,'#ffd23f')
    c.pose('R',(356,298),'#4a5fa8',grip=(290,366),rot=6,prop=True,hand='top')
    c.pose('L',(38,252),'#4a5fa8',hand='top')
    c.g('p'); c.rect(270,300,96,68,10,'#7a4a24',rot=-8); c.rect(278,304,80,56,6,WHITE,6,rot=-8)
    c.path('M318,304 L322,362','none',5,'#9fb0c3',_deco=1)
    for y in (322,338): c.path(f'M288,{y+4} L310,{y+1}','none',4,'#9fb0c3',_deco=1); c.path(f'M330,{y-1} L352,{y-4}','none',4,'#9fb0c3',_deco=1)
    sparkle(c,372,292,9,'#fff0a0',.2)
    # ひらめき電球（左手の上）
    c.g('bg'); c.circ(36,92,18,'#ffe27a',6,_w=('pulse',36,92,0)); c.rect(28,108,16,10,3,'#9fb0c3',5); c.path('M36,60 L36,48 M12,70 L2,60 M60,70 L70,60 M8,92 L-6,92 M64,92 L78,92','none',6,'#ffd23f',_deco=1,_w=('pulse',36,82,.2))
    return c
CH=[('creator','クリエイター',creator),('innovator','イノベーター',innovator),('artist','アーティスト',artist),('meister','マイスター',meister),('entertainer','エンターテイナー',entertainer),('producer','プロデューサー',producer),('partner','パートナー',partner),('advisor','アドバイザー',advisor)]
VB='0 -100 460 560'
CSS='''
.bob{animation:hop var(--bd,1.5s) cubic-bezier(.35,0,.35,1) infinite}
@keyframes hop{0%{transform:translateY(0) scale(1,1)}8%{transform:translateY(0) scale(1.04,.95)}34%,58%{transform:translateY(-22px) scale(.98,1.03)}84%{transform:translateY(0) scale(1.04,.95)}100%{transform:translateY(0) scale(1,1)}}
.shadow{animation:shad var(--bd,1.5s) cubic-bezier(.35,0,.35,1) infinite}
@keyframes shad{0%,100%{transform:scale(1)}34%,58%{transform:scale(.8)}}
.hd{animation:hd 3.1s ease-in-out infinite}
@keyframes hd{0%,100%{transform:rotate(0)}25%{transform:rotate(-3.5deg)}75%{transform:rotate(3.5deg)}}
.armR{animation:armR var(--bd,1.5s) ease-in-out infinite}
@keyframes armR{0%,100%{transform:rotate(0)}34%,58%{transform:rotate(-9deg)}84%{transform:rotate(3deg)}}
.armL{animation:armL var(--bd,1.5s) ease-in-out infinite}
@keyframes armL{0%,100%{transform:rotate(0)}34%,58%{transform:rotate(9deg)}84%{transform:rotate(-3deg)}}
.eye{animation:blink 4.4s infinite}
@keyframes blink{0%,90%,100%{transform:scaleY(1)}94%{transform:scaleY(.1)}}
.tw{animation:tw 1.8s ease-in-out infinite}
@keyframes tw{0%,100%{transform:scale(1) rotate(0);opacity:1}50%{transform:scale(.5) rotate(35deg);opacity:.55}}
.fl{animation:fl 2.4s ease-in-out infinite}
@keyframes fl{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-9px) rotate(16deg)}}
.beat{animation:beat 1.5s ease-in-out infinite}
@keyframes beat{0%,60%,100%{transform:scale(1)}15%{transform:scale(1.2)}30%{transform:scale(1)}45%{transform:scale(1.12)}}
.rise{animation:rise 2.4s ease-out infinite}
@keyframes rise{0%{transform:translateY(0);opacity:1}70%{opacity:.8}100%{transform:translateY(-34px);opacity:0}}
.drip{animation:drip 1.8s ease-in infinite}
@keyframes drip{0%{transform:translateY(0);opacity:1}100%{transform:translateY(30px);opacity:0}}
.spin{animation:spin 36s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.pulse{animation:pulse 1.2s ease-in-out infinite}
@keyframes pulse{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.2);opacity:.45}}
.wv{animation:wv 1.1s ease-in-out infinite}
@keyframes wv{0%,100%{opacity:1}50%{opacity:.15}}
.wave{animation:wave 1s ease-in-out infinite}
@keyframes wave{0%,100%{transform:skewY(0) scaleX(1)}25%{transform:skewY(8deg) scaleX(.93)}75%{transform:skewY(-8deg) scaleX(1.05)}}
.snipA{animation:snipA 2.2s ease-in-out infinite}
@keyframes snipA{0%,60%,100%{transform:rotate(0)}10%,30%{transform:rotate(-14deg)}20%,40%{transform:rotate(0)}}
.snipB{animation:snipB 2.2s ease-in-out infinite}
@keyframes snipB{0%,60%,100%{transform:rotate(0)}10%,30%{transform:rotate(14deg)}20%,40%{transform:rotate(0)}}
.slosh{animation:slosh 1.1s ease-in-out infinite}
@keyframes slosh{0%,100%{transform:rotate(0)}50%{transform:rotate(-3deg)}}
.sway{animation:sway var(--bd,1.5s) ease-in-out infinite}
@keyframes sway{0%,100%{transform:rotate(0)}40%{transform:rotate(9deg)}}
.sway2{animation:sway2 var(--bd,1.5s) ease-in-out infinite}
@keyframes sway2{0%,100%{transform:scale(1)}40%{transform:scale(1.07)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
'''
import re as _re
CSS=_re.sub(r'\s*\n\s*','',CSS.strip())
def doc(c,sticker=True,anim=True,bg=True):
    g=c.svg('main',anim,bg); b=c.svg('border',anim,bg) if sticker else ''
    css=f'<style>{CSS}</style>' if anim else ''
    sh='<ellipse class="shadow" cx="200" cy="440" rx="104" ry="12" fill="#15243b" opacity=".13" style="transform-origin:200px 440px"/>' if anim else ''
    open_b='<g class="bob" style="transform-origin:200px 436px">' if anim else ''
    close_b='</g>' if anim else ''
    sty=f' style="--bd:{c.bd}s"' if anim else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" width="920" height="1120"{sty}>{css}'
            f'<g stroke-linejoin="round" stroke-linecap="round" transform="translate(230 440) scale({OUT}) translate(-230 -440)"><g transform="translate(4,0)">{sh}{open_b}{b}\n{g}{close_b}</g></g></svg>')
if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out,exist_ok=True)
    for k,jp,fn in CH:
        c=fn()
        open(f'{out}/{k}.svg','w').write(doc(c,True,True,True))
        open(f'{out}/{k}_static.svg','w').write(doc(c,True,False,True))
        open(f'{out}/{k}_sticker.svg','w').write(doc(c,True,False,False))
        open(f'{out}/{k}_plain.svg','w').write(doc(c,False,False,False))
    print('ok')
