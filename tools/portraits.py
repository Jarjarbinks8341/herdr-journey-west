"""Render all Journey West portraits. An optional PNG path adds a contact sheet."""
from collections import defaultdict
from pathlib import Path
import sys
from PIL import Image, ImageDraw

PALETTES = {
    # ink, hair, glint, four skin tones, blush, four costume tones, bronze, gold
    'tangseng': '21151b 49292a 925338 a45842 d8916e f5bb93 ffe1bc b73a39 701827 b6212a ef4131 ff8060 c47b28 ffd575',
    'wukong': '1e121a 743114 c76920 a44226 e68146 ffb973 ffe099 b62222 773214 c16b18 ffca35 fff18c df9224 ffe158',
    'bajie': '16131e 262331 565369 914d40 c67f66 efae8b ffdbb1 c55149 171724 2b2b39 494957 ccc5b9 b88c4c ffe29b',
    'wujing': '0d1117 192128 38444a 6b3427 a65530 d88648 ffc077 9f4231 16443f 197367 39a584 9fd4be 8799ad effbff',
    'bailongma': '111323 222234 464659 945346 c58368 edb297 ffddbe 922334 706e86 b4bdce e2e7ed fffcf2 b78239 ffe195',
    'nezha': '190e20 292137 55445e 974737 d67753 f6a978 ffdbab c62238 76123b b42550 f25768 ffada0 d38926 ffe17d',
    'erlang': '101525 23263a 474c60 844034 b7674d e4a17b ffd5a4 922e34 253b64 5278a3 a5c4df f4ffff 9c7037 ffdd8c',
    'niumowang': '120f18 30212a 765046 46252a 713e31 a06040 d89a57 db2328 171928 323345 57586a a5a3ad b27829 ffdb77',
    'tieshan': '1b1016 191722 3a3852 d2a08c eec3ab f9dcc6 fff0dd b8243a 321733 8c1a24 71316c b66499 d99536 ffe593',
    'macaque': '110f1b 493b45 887579 533541 866056 b48974 e2b699 ff3138 221832 402755 794799 c68cdd 8b58a3 edafff',
}
CAST = ('tangseng','wukong','bajie','wujing','bailongma','nezha','erlang','niumowang','tieshan','macaque')
POSES = ('','work','2','idle','idle-2','blocked','done')


class Portrait:
    def __init__(self, name, rare):
        self.colors = dict(zip('ihHdsmlrabcetg', PALETTES[name].split()))
        if rare:
            self.colors.update(zip('abcetg', '55331b 93521b d58d27 ffe183 f7bb36 fff5bd'.split()))
        self.image = Image.new('RGB', (48,48), '#242328')
        self.draw = ImageDraw.Draw(self.image)
        self.flip = False

    def points(self, xy):
        return [(47-x if self.flip else x,y) for x,y in zip(xy[::2],xy[1::2])]

    def p(self, k, *xy, edge=None):
        self.draw.polygon(self.points(xy), '#'+self.colors.get(k,k),
                          '#'+self.colors[edge] if edge else None)

    def l(self, k, *xy, width=1):
        self.draw.line(self.points(xy), '#'+self.colors.get(k,k), width)

    def sides(self):
        for self.flip in (False,True):
            yield self.flip
        self.flip = False


def tangseng(q):
    p,l = q.p,q.l
    p('b',-1,48,1,41,14,33,33,33,46,40,49,48,edge='i')
    p('c',1,47,2,41,13,35,22,47)
    p('a',32,36,44,40,39,41,47,47,32,47)
    for x in (5,13,31,39):
        l('t',x,38,x+4,48)
    l('g',1,44,14,39,23,44)
    l('g',3,40,7,47)
    l('g',35,36,43,47)
    l('g',35,41,41,38)
    l('t',29,45,44,40)
    p('s',15,32,32,32,30,39,24,44,16,38)
    for right in q.sides():
        p('fff6df',12,35,15,32,26,43,23,47,edge='h')
        p('g',7,38,12,34,22,48,18,48)
        for x,y in [(11,36),(13,39),(15,42),(18,45),(21,47)]:
            p('h',x-2,y,x,y-2,x+2,y,x,y+2,edge='i')
            l('H',x-1,y,x,y-1)
        p('s',9,14,13,15,13,34,8,41,7,39,edge='i')
        l('fff1cf',10,17,9,33,8,38,width=2)
        p('m' if not right else 's',12,21,8,20,7,23,10,30,14,29,edge='h')
        l('d',9,23,11,24,11,27)
    p('d',10,15,37,15,36,27,33,33,27,38,20,38,14,33,11,27,edge='i')
    p('s',11,16,35,16,34,28,31,33,26,37,20,37,13,30)
    p('m',12,18,32,17,33,27,30,33,26,36,20,36,13,29)
    p('l',13,18,28,18,25,21,22,21,21,28,16,30,13,27)
    l('l',26,27,30,27,width=2)
    l('s',24,25,25,29,22,29)
    l('l',22,28,23,26)
    l('r',23,18,23,19)
    p('a',9,18,6,10,11,6,36,6,41,10,38,18,30,16,16,16,edge='i')
    for x,y in [(10,7),(37,7),(16,4),(31,4),(23,1)]:
        p('g',x-4,14,x-4,y+4,x,y,x+4,y+4,x+4,14,edge='h')
        p('c',x-3,13,x-3,y+5,x,y+1,x+3,y+5,x+3,13)
        l('g',x-2,12,x,10,x+2,12,width=2)
        l('fff5bc',x,y+3,x,y+4,width=2)
        if y < 7:
            l('g',x,9,x,11,width=2)
            l('a',x-2,10,x-2,8)
    l('g',10,16,17,14,30,14,37,16,width=2)
    l('c',21,14,25,14)

    l('i',5,15,5,48,width=5)
    l('884429',5,15,5,48,width=3)
    l('d58c46',4,15,4,47)
    l('g',5,14,5,19,width=3)
    q.draw.ellipse((1,5,8,15),outline='#ffcd56',width=2)
    for x,y in [(1,10),(5,10),(3,12),(3,3)]:
        q.draw.ellipse((x,y,x+3,y+5),outline='#a7611e')
        l('g',x,y+3,x,y+1,x+2,y)
    l('fff6bc',4,5,6,5)


def wukong(q):
    p,l = q.p,q.l
    # Travelling clothes and a close-fitting fillet.
    p('b',-1,48,2,38,12,31,34,31,45,37,49,48,edge='i')
    for right in q.sides():
        p('c',1,47,3,38,11,33,19,40,15,48)
        p('e',2,44,4,38,10,35,6,40)
        l('b',6,47,11,40,10,46)
        l('e',13,47,15,41)
    p('i',6,34,9,26,14,24,35,24,42,34,39,39,28,41,24,48,16,48,20,41,10,39)
    for right in q.sides():
        p('272433',8,34,10,29,14,28,19,38,12,37)
        l('443a41',9,34,11,30,12,30)
        l('342f36',13,38,20,40)
    l('342f36',22,41,19,47,width=2)
    for right in q.sides():
        p('H',11,18,7,16,4,18,5,23,8,26,12,25,edge='i')
        l('g',6,21,6,18,9,18)
        l('h',8,23,7,20,9,20,10,22)
    # The staff slopes outwards below the ear, behind the scarf.
    l('i',39,3,45,35,width=6)
    l('a31522',39,3,45,35,width=4)
    l('ff492c',38,3,44,35,width=2)
    l('t',39,3,40,10,width=5)
    l('g',38,3,39,10,width=3)
    l('fff2ab',38,3,39,9)
    l('h',38,8,42,7)
    l('g',38,12,42,11)
    p('h',9,15,12,9,18,5,28,5,35,9,38,16,37,24,35,28,33,32,28,36,19,36,14,32,12,28,10,24,edge='i')
    p('H',10,16,13,9,20,5,29,6,35,12,36,21,34,27,32,31,27,35,20,35,15,31,13,27,11,23)
    p('c',11,17,14,10,20,6,28,6,32,10,26,14,23,18,18,14)
    for right in q.sides():
        l('t',11,22,12,26,13,24,15,28)
        l('c',14,29,17,32,17,30,21,34)
    p('s',12,18,16,13,20,14,23,18,27,14,32,14,35,19,34,23,31,26,32,29,30,32,27,34,20,34,17,32,15,29,16,26,13,23)
    for right in q.sides():
        p('m',13,19,16,15,19,15,23,19,23,26,19,25,14,22)
        l('l',14,18,17,15,19,16)
    p('m',16,29,19,25,28,25,31,29,27,33,20,33)
    l('l',17,28,20,26,26,26)
    l('l',22,24,23,21)
    l('d',20,24,22,25,25,25,27,24)
    l('h',21,24,22,25)
    l('h',26,24,25,25)
    l('h',10,16,15,10,21,8,27,8,33,10,37,16,width=3)
    l('g',10,15,15,10,21,8,27,8,33,10,37,15)
    l('fff8cb',12,12,16,9,21,7)
    p('i',15,9,19,5,18,2,22,4,25,4,28,1,28,5,32,9,27,7,21,7)
    l('645052',18,2,21,4,25,4,28,1)
    l('443942',17,7,19,5)


def bajie(q):
    p,l = q.p,q.l
    l('75452a',33,39,42,6,width=4)
    l('db934c',32,39,41,6)
    for x in range(20,46,3):
        l('101421',x,4,x,14,width=3)
        l('97aec7',x,4,x,12,width=2)
        l('e1f1fc',x,5,x,10)
        l('657692',x,13,x,14)
    p('657692',18,1,46,1,46,5,18,5,edge='i')
    l('e1f1fc',19,2,45,2)
    l('t',41,2,41,5,width=2)
    # Black outer robe, red lining and a knotted brown scarf.
    p('a',0,48,0,39,11,32,36,32,47,39,48,48,edge='i')
    p('r',11,35,34,35,37,48,12,48)
    for right in q.sides():
        p('b',0,47,1,40,12,33,16,48,edge='i')
        p('c',1,43,4,39,12,35,6,41)
        l('e',12,35,16,47)
        l('a',5,47,9,41,8,47)
    p('70402d',11,34,35,34,32,39,22,42,17,48,14,48,16,42,12,40,edge='i')
    l('ad7750',14,38,20,41,24,40)
    l('ad7750',16,46,18,43,23,43,25,47)
    # Ears hang from the temples, with the far edge folded inward.
    for right in q.sides():
        p('s',13,16,8,19,3,24,1,30,1,36,5,35,11,32,14,23,edge='i')
        p('d',11,20,5,25,3,30,3,34,9,31)
        l('m',2,30,4,25,10,19)
        l('s',5,31,6,27,9,23)
    p('d',10,16,37,16,36,28,33,34,28,39,19,39,13,34,10,27,edge='i')
    p('s',11,17,35,17,34,29,30,35,26,38,20,38,14,33,11,26)
    p('m',12,18,32,17,33,27,29,34,25,37,20,37,14,32,12,26)
    p('l',13,20,18,16,28,17,22,21,18,27,13,28)
    for right in q.sides():
        l('s',14,29,17,28,width=2)
        l('d',16,32,17,31)
    # Ribbed cap with a gilt knot over the brow.
    p('h',10,19,11,9,14,4,19,1,28,1,33,4,36,10,37,19,30,16,17,16,edge='i')
    p('H',12,13,13,8,16,4,20,3,17,7,16,12)
    p('494957',19,11,20,5,23,2,22,11)
    l('i',27,3,29,7,30,12)
    l('i',11,17,18,14,29,14,36,17,width=3)
    for right in q.sides():
        l('t',11,17,18,14,24,14)
        l('g',12,16,18,13,23,13)
        l('g',23,13,20,10,18,10,17,12,19,13,23,10)
    l('fff6d2',23,10,24,11)
    # Near end of the rake crosses the outer edge of the cap.
    for x in (33,36,39,42,45):
        l('101421',x-1,5,x-1,14)
        l('97aec7',x,5,x,12,width=2)
        l('e1f1fc',x,6,x,10)
    l('657692',31,3,39,3,width=3)
    l('e1f1fc',31,2,39,2)
    p('s',18,28,21,25,26,25,29,28,29,31,26,33,21,33,18,31,edge='d')
    p('m',19,28,21,26,26,26,28,28,27,31,20,31)
    l('l',19,28,21,26,25,26)
    for right in q.sides():
        l('d',20,29,20,30)
        l('h',21,29,21,31)


def wujing(q, state):
    p,l = q.p,q.l
    # Wooden shaft behind the shoulder and hair.
    l('i',44,40,40,12,width=5)
    l('884529',44,40,40,12,width=3)
    l('dfa060',43,40,39,12)
    p('91aac1',35,1,37,6,40,8,43,7,46,2,46,9,43,13,39,13,35,9,edge='i')
    l('f3fcff',35,3,36,7,39,10,42,10,45,7,46,4)
    l('ebf7ff',39,13,42,13)
    l('78869c',39,14,42,14)
    p('b',0,48,2,39,14,32,33,32,46,39,48,48,edge='i')
    p('c',14,36,23,41,33,36,21,46)
    l('a',30,39,19,47)
    for right in q.sides():
        p('523677',0,45,2,37,14,32,10,48,edge='i')
        p('8056b5',1,42,3,37,13,33,8,44,6,39)
        l('b68ddb',3,37,10,34)
        p('h',24,6,15,7,9,11,7,16,8,18,5,22,8,27,7,31,13,36,24,32,edge='i')
        l('H',9,17,10,13,14,10)
        l('H',7,23,9,21,10,23)
        l('H',9,29,10,31,12,31)
        l('t',11,24,8,25,8,28,10,30,12,28)
        for x,y in [(12,35),(11,40),(10,46)]:
            p('h',x-3,y-1,x-1,y-3,x+1,y-3,x+3,y-1,x+3,y+1,x+1,y+3,x-1,y+3,x-3,y+1,edge='i')
            l('H',x-2,y,x-1,y-2,x+1,y-2)
            l('e',x-1,y-2,x,y-2)
    p('d',11,14,21,6,27,6,36,14,35,26,29,33,18,33,12,26,edge='i')
    p('s',12,14,22,7,26,7,34,14,34,25,28,30,17,30,12,24)
    p('m',13,14,22,7,26,8,32,14,30,19,32,23,26,25,23,19,20,24,15,25,13,22)
    p('l',15,13,22,9,27,11,21,12,20,15,15,15)
    l('s',20,14,26,14)
    l('l',15,22,19,22)
    p('h',11,24,17,28,23,26,31,28,36,23,36,32,33,37,31,36,29,40,26,39,23,41,17,39,13,35,11,30,edge='i')
    for right in q.sides():
        l('H',13,28,14,32,17,35)
        l('i',16,31,19,36,20,38)
        l('H',21,35,23,37)
        p('t',9,14,14,9,23,4,24,7,edge='i')
        l('g',11,12,18,7,23,5,width=2)
        p('t',24,7,19,7,16,5,16,3,18,1,21,1,24,4)
        l('g',23,5,20,2,18,2,17,4,19,6,21,5,20,4)
        ask = state == 'blocked'
        work = state in ('work','2')
        l('i',12,18,16,15,19,15,22,17 if not ask else 14)
        l('h',13,18,16,16,19,16,22,18 if not ask else 15)
        if state.startswith('idle') or state=='done':
            l('i',14,20,17,21 if state!='done' else 19,20,20)
        else:
            l('fff0ce',15,20,20,20)
            if ask:
                l('fff0ce',15,21,20,21)
            l('i',14,19,17,18,21,20 if work else 19)
            l('i',17,19,17,21 if ask else 20)
            l('i',18,19,18,21 if ask else 20)
        p('i',24,26,20,25,16,28,15,32,19,29,24,28)
        l('H',18,28,21,26)
    p('m',22,19,24,19,26,25,21,25)
    l('l',23,20,22,24,24,24)
    l('d',20,25,22,26,25,26,27,25)
    if state=='done':
        l('fff0ce',20,29,22,30,25,30,27,29)
    elif state=='blocked':
        l('r',23,29,23,31,width=2)
    else:
        l('s',20,30,27,30)
        l('d',22,31,25,31)


def expression(q, name, state):
    l,p = q.l,q.p
    monkey = name == 'wukong'
    pig = name == 'bajie'
    x,y = {'wukong':(18,20),'bajie':(17,24),'tangseng':(17,24)}[name]
    work = state in ('work','2')
    sleep = state.startswith('idle')
    ask = state == 'blocked'
    done = state == 'done'
    for right in q.sides():
        tilt = -2 if ask else 1 if work or (monkey and not sleep and not done) else 0
        l('h' if not monkey else 'i',x-3,y-3,x-1,y-4,x+3,y-3+tilt,
          width=1)
        if (monkey or work) and not ask:
            l('i',x-2,y-4,x+2,y-4+tilt)
        if sleep or done:
            dy = -1 if done else 1
            l('i',x-2,y,x-1,y+dy,x+1,y+dy,x+2,y)
        elif pig and not ask:
            l('i',x-2,y,x-1,y-1,x+1,y-1,x+2,y)
            l('i',x-1,y,x+1,y)
        else:
            h = 3 if ask or monkey else 2
            l('fff6da',x-2,y,x+2,y,width=h)
            l('i',x-3,y-1,x+2,y-1)
            l('i',x,y-1,x,y+h-2)
            l('i',x+1,y-1,x+1,y+h-2)
            if monkey:
                l('ffcd14',x-1,y,x-1,y+1)
                l('ffcd14',x+2,y,x+2,y+1)
            if ask:
                l('i',x-2,y+2,x+2,y+2)
    y = 34 if pig else 30 if monkey else 32
    k = 'h' if pig or monkey else 'r'
    if ask:
        l(k,23,y,23,y+2,width=3)
    elif pig and not (sleep or done or work):
        l('h',19,34,21,35,26,35,28,34)
        l('r',22,36,25,36)
    elif done or (pig and not sleep):
        p('h',18,y-1,22,y,26,y,29,y-1,26,y+2,21,y+2)
        l('r',22,y+1,25,y+1)
    elif work or sleep:
        l(k,21,y,26,y)
    elif monkey:
        l('i',18,29,21,30,26,30,29,28)
    else:
        l(k,20,31,22,32,25,32,27,31)


def paint(name,state='',rare=False):
    rare = rare and name != 'macaque'
    q = Portrait(name,rare)
    if name in NEW:
        NEW[name](q,state)
    else:
        {'wukong':wukong,'tangseng':tangseng,'bajie':bajie}[name](q)
        expression(q,name,state)
    if state in ('2','idle-2'):
        q.image.paste(q.image.copy(),(0,-1 if state=='2' else 1))
    badge = 'working' if state in ('work','2') else '' if state.startswith('idle') else state
    frame(q,badge)
    if state=='2':
        q.l('ffedb1',35,34,40,39,35,44,width=2)
    if rare:
        q.draw.rectangle((0,0,47,47),outline='#ffdc67',width=1 if badge else 2)
    if name=='macaque':
        q.draw.rectangle((0,0,47,47),outline='#bc78f6',width=1 if badge else 2)
    return q.image


def frame(self,state):
    color = {"working":"#efaf45", "blocked":"#ff6553", "done":"#63dca4"}.get(state,"#897052")
    self.draw.rectangle((0,0,47,47), outline=color, width=3 if state else 1)
    if state:
        self.draw.rectangle((31,31,47,47), fill=color)
        if state == "working":
            self.p("i",35,34,40,34,45,39,40,44,35,44,40,39)
        elif state == "blocked":
            self.draw.rectangle((38,33,41,39),fill="#"+self.colors["i"])
            self.draw.rectangle((38,42,41,45),fill="#"+self.colors["i"])
        else:
            self.l("i",34,39,38,43,45,34,width=4)


def sheet(path):
    out = Image.new('RGB',(984,3000),'#171e25')
    for i,name in enumerate(CAST):
        x = 18+324*(i%3)

        def put(im,dx,y,size):
            out.paste(im.resize((size,size),Image.Resampling.NEAREST),(x+dx,y+1000*(i//3)))

        normal = paint(name)
        put(normal,0,16,300)
        if name != 'macaque':
            put(paint(name,rare=True),0,328,192)
        else:
            put(normal,0,328,192)
        put(normal.resize((36,36),Image.Resampling.NEAREST),192,370,108)
        for j,state in enumerate(POSES[1:]):
            put(paint(name,state),156*(j%2),532+156*(j//2),144)
    out.save(path)


def eye(q,state,x,y,iris='i',stern=False):
    l=q.l
    if state.startswith('idle') or state=='done':
        l('i',x-3,y,x-1,y+(-1 if state=='done' else 1),x+1,y+(-1 if state=='done' else 1),x+3,y)
        return
    ask=state=='blocked'
    tilt=-1 if ask else int(stern or state in ('work','2'))
    l('i',x-4,y-3,x-2,y-4,x+3,y-3+tilt)
    for dy in range(3 if ask else 2):
        l('fff0cd',x-2,y+dy,x+2,y+dy)
        l(iris,x-1,y+dy,x+1,y+dy)
    l('i',x-3,y-1,x+1,y-1,x+2,y-1+tilt)
    l('i',x,y,x,y+1)
    if ask:
        l('i',x-2,y+3,x+2,y+3)


def mouth(q,state,y,smile=False):
    if state=='blocked':
        q.l('h',23,y-1,23,y+1,width=3)
    elif state=='done':
        q.p('r',19,y-1,28,y-1,25,y+2,22,y+2)
        q.l('fff8df',21,y,26,y)
    elif smile and not state:
        q.l('h',19,y-1,21,y,26,y,29,y-2)
    else:
        q.l('h',21,y,26,y)


def bailongma(q,state):
    p,l=q.p,q.l
    # The young dragon prince in a pearl coronet and embroidered white robe.
    p('a',0,48,0,40,15,33,32,33,47,40,48,48,edge='i')
    p('s',16,31,31,31,29,40,22,42,17,38)
    for right in q.sides():
        p('c',0,48,1,39,14,34,22,47)
        p('e',1,41,12,36,8,43,3,45)
        l('t',0,39,7,38,13,35)
        l('g',1,40,7,39,12,36)
        l('t',3,47,9,44,9,41,6,41,5,43,7,43)
        p('r',10,36,16,32,19,39,25,45,21,48,13,42,edge='i')
        l('t',12,37,15,41,20,44)
        for x,y in [(13,37),(15,40),(18,42)]:
            l('g',x,y,x+1,y-1)
        p('e',15,34,17,32,24,40,22,43,17,39,edge='b')
    p('e',19,40,23,38,28,39,34,46,29,48,25,43,24,48,19,48,21,43,edge='a')
    l('b',23,41,22,46)
    l('b',26,40,30,45)
    p('h',9,23,9,15,13,10,19,7,28,7,35,11,38,16,37,25,33,30,13,30,edge='i')
    p('H',11,17,13,12,20,9,27,9,18,12)
    for right in q.sides():
        p('s',12,22,8,20,8,25,11,29,14,28,edge='i')
        l('d',10,23,11,26)
    p('d',11,17,15,14,29,12,35,16,35,27,32,33,27,38,20,38,14,32,12,27,edge='i')
    p('s',12,17,29,13,34,16,34,27,31,33,26,37,21,37,15,32,13,27)
    p('m',13,17,29,14,32,17,32,28,29,33,26,36,21,36,15,30)
    p('l',14,18,24,15,28,16,22,19,21,28,16,29,14,26)
    l('l',26,27,30,27)
    l('s',24,24,25,29,22,29)
    l('l',22,28,23,25)
    for right in q.sides():
        eye(q,state,17,23,'h')
        l('h',14,20,16,19,20,20)
        if not state.startswith('idle') and state!='done':
            l('fffdf4',16,23,16,23)
    mouth(q,state,32)
    if not state:
        l('r',21,32,26,32)
        l('s',22,33,25,33)
    for right in q.sides():
        p('t',16,10,11,5,12,1,15,2,17,5,23,3,24,9,edge='i')
        l('g',17,9,13,5,13,2,16,5,19,6)
        l('r',17,7,21,5)
        l('g',17,9,23,8)
    p('g',19,5,21,1,26,1,28,5,24,9,edge='t')
    p('b',21,4,23,2,25,2,26,5,24,7,22,6)
    l('fffdf3',22,4,24,3)


def celestial(q,state,child):
    p,l=q.p,q.l
    if child:
        q.draw.ellipse((1,17,30,46),outline='#d48c25',width=4)
        q.draw.ellipse((2,18,29,45),outline='#fff09d')
    else:
        # Separate the three steel points from the winged crown.
        l('i',40,40,42,16,width=5)
        l('38344a',40,40,42,16,width=3)
        l('77728d',39,40,41,16)
        p('708faa',38,6,40,11,42,2,44,11,46,6,46,15,42,20,39,15,edge='i')
        l('f0fbff',38,7,40,14,42,17,44,14,46,7)
        l('f0fbff',42,3,42,16)
        l('b1cfe2',43,7,43,14)
        l('g',40,19,44,19)
    p('a',0,48,1,40,16,32,31,32,47,40,48,48,edge='i')
    for right in q.sides():
        p('b',1,47,3,40,14,34,23,47)
        p('c',2,44,5,39,12,36,7,43)
        if child:
            p('c',10,33,19,36,24,45,13,42,edge='a')
            l('e',11,35,17,39,22,43)
            p('b',16,34,23,37,24,45,18,41,edge='a')
            l('r',1,31,6,40,13,45,21,47,width=4)
            l('c',2,31,7,39,14,44,22,46)
        else:
            p('c',5,41,13,36,22,46,4,46,edge='a')
            l('e',6,41,13,38,19,44)
            l('a',7,44,13,40,17,44)
            l('g',13,33,23,45)
    p('h',9,24,10,13,17,7,30,7,37,13,38,25,33,35,14,35,edge='i')
    for right in q.sides():
        p('s',12,22,8,21,8,26,13,30,edge='i')
        l('g',10,28,10,31,width=2)
    p('d',11,16,18,12,32,12,36,18,34,29,27,37,20,37,13,30,edge='i')
    p('s',12,17,34,16,33,29,26,36,21,36,14,29)
    p('m',13,17,31,15,32,28,26,35,21,35,14,29)
    p('l',14,17,22,16,20,22,21,27,16,29,13,26)
    l('s',24,24,25,28,22,28)
    l('l',22,27,23,25)
    for right in q.sides():
        eye(q,state,17,23,'h',not child)
    mouth(q,state,31,child)
    if child:
        for right in q.sides():
            p('h',4,12,3,7,6,3,12,2,16,6,16,11,11,15,edge='i')
            l('H',5,9,7,5,12,4)
            l('r',6,19,10,12,14,8,width=3)
            l('g',10,11,12,9)
            p('h',10,19,12,11,19,7,24,7,24,11,19,16,20,13,14,19,15,16)
            l('H',13,14,18,10,21,10)
            l('s',14,27,17,27,width=2)
        p('r',22,17,23,14,25,17,23,19)
        l('i',40,37,43,13,width=4)
        l('be7130',40,37,43,13,width=3)
        l('ffe59a',39,37,42,13)
        p('a',42,13,46,14,46,25,43,21,39,26,37,25,39,17,edge='i')
        p('ec2027',42,14,45,15,45,22,43,18,39,24,40,18)
        l('ff7652',42,16,40,20)
        p('d98726',43,2,46,10,43,15,39,10,edge='i')
        p('fff4bb',43,4,43,12,40,10)
        l('ffbd36',44,6,45,10,44,11)
        l('g',41,14,45,14)
        p('c',20,42,23,38,27,42,23,47,edge='g')
    else:
        for right in q.sides():
            p('b',10,21,9,10,13,13,16,5,20,9,24,1,24,12,edge='i')
            p('c',11,17,10,13,13,15,16,7,18,12,23,5,23,11)
            l('e',11,18,17,13,22,12)
            l('e',14,12,16,7)
            l('i',13,19,17,19,21,21)
        p('g',20,9,23,2,27,9,23,12,edge='a')
        p('e',20,16,23,11,26,16,23,21,edge='h')
        l('i',23,14,23,18,width=2)
        l('g',23,15,23,16)
        p('c',17,44,23,39,30,44,24,48,edge='a')
        l('e',19,44,23,41,27,44)


def beast(q,state,bull):
    p,l=q.p,q.l
    p('a',0,48,0,40,16,32,31,32,47,40,48,48,edge='i')
    for right in q.sides():
        p('r' if bull else 'b',0,48,1,40,13,34,8,47)
        l('ff6850' if bull else 'c',2,44,5,40,11,37)
        p('b',6,47,12,37,23,44,23,48,edge='i')
        l('g',7,47,12,38,23,45)
        l('c',11,45,14,42,18,45)
    p('h',7,23,12,13,20,8,28,8,36,13,40,23,35,32,29,39,18,39,12,32,edge='i')
    if bull:
        p('s',9,21,14,13,32,12,38,22,32,32,15,32)
        p('m',13,19,18,14,25,13,30,17,24,20,21,27)
        for right in q.sides():
            p('s',12,22,7,19,2,20,6,26,12,26,edge='i')
            l('d',5,22,10,24,width=2)
            p('b9a27f',16,13,12,20,5,17,1,10,2,1,6,9,10,12,edge='i')
            p('fff0c4',3,5,6,11,12,14,9,16,5,13)
            l('H',12,13,10,18,width=2)
            p('h',10,18,17,10,14,9,22,7,24,4,24,13,19,17,19,14)
            l('H',12,16,18,12,17,15,22,11)
            eye(q,state,16,23,'r',True)
            l('i',11,19,15,19,21,22,width=2)
            l('m',12,26,16,27)
        p('H',12,32,16,28,21,26,27,26,34,29,35,34,31,38,16,38,edge='i')
        p('m',14,32,18,28,28,27,33,30,30,34,16,34)
        l('l',17,30,21,28,26,28)
        for right in q.sides():
            l('i',17,30,20,32,width=2)
            l('i',16,36,21,35)
        mouth(q,state,36)
        q.draw.ellipse((18,31,29,42),outline='#6c421e',width=3)
        q.draw.ellipse((19,31,28,41),outline='#ffcb46',width=2)
        l('fff4a2',20,34,20,37)
        # Iron staff in front of the far shoulder, below the horn.
        l('i',40,47,43,19,width=7)
        l('444152',40,47,43,19,width=5)
        l('8d91a2',39,47,42,19,width=2)
        l('272535',41,47,44,19)
        p('535262',39,18,41,16,46,16,47,19,46,27,38,26,edge='i')
        l('c4c7d1',40,19,45,19)
        l('9699ab',40,20,40,24,width=2)
        l('211e2b',44,20,44,24,width=2)
        l('b18142',39,25,45,26,width=2)
        l('ffdc80',39,25,42,25)
    else:
        for right in q.sides():
            for x,y in [(4,9),(2,17),(4,25)]:
                p('H',x+9,y+3,x+4,y,x,y,x,y+5,x+4,y+8,x+8,y+7,edge='i')
                l('l',x+1,y+3,x+1,y+1,x+4,y+1)
                l('d',x+3,y+5,x+3,y+3,x+7,y+5,width=2)
            p('h',12,14,9,22,12,29,9,35,15,33,14,38,21,35,22,18)
            l('H',12,27,14,31,12,33,17,31,16,35)
        p('s',11,21,15,16,20,17,23,21,28,17,33,17,36,22,33,27,30,28,32,33,27,37,20,37,15,33,17,28,13,26)
        for right in q.sides():
            p('m',13,22,16,18,22,22,23,27,17,26)
            eye(q,state,18,23,'r',True)
            l('i',14,19,17,19,22,22,width=2)
            p('a',10,17,9,5,17,11,19,6,24,2,24,19,17,15,edge='i')
            l('c',10,7,15,13,19,11,23,16)
            l('e',11,16,17,14,23,18)
        p('r',21,10,23,5,26,10,23,14,edge='t')
        p('m',16,32,20,28,28,28,31,32,26,35,20,35)
        l('l',18,31,21,29,26,29)
        l('i',20,26,23,28,27,26,width=2)
        mouth(q,state,33,True)


def tieshan(q,state):
    p,l=q.p,q.l
    # Mirror around the face, which sits to the right of the fan.
    def mirror(coords):
        return [30+sign*(v-30) if i%2==0 else v for i,v in enumerate(coords)]
    def line(k,*coords,**kw):
        l(k,*mirror(coords),**kw)
    def poly(k,*coords,**kw):
        p(k,*mirror(coords),**kw)
    p('a',9,48,13,36,25,31,35,31,46,36,48,48,edge='i')
    p('s',26,26,34,26,35,35,30,41,25,35)
    p('m',27,31,32,32,33,36,30,39,27,36)
    for sign in (1,-1):
        poly('c',12,48,15,36,24,32,30,44,27,48)
        line('e',15,37,23,34,20,41)
        poly('h',22,34,25,32,30,42,30,46,25,41,edge='i')
        line('t',22,35,25,39,30,44)
        line('i',25,33,27,35,30,36)
        line('g',26,34,27,34)
    p('h',28,37,30,35,32,37,30,40,edge='i')
    l('H',29,37,30,37)

    p('h',18,21,18,14,22,10,25,5,30,4,35,5,38,10,42,14,42,21,
      39,29,35,27,25,27,21,29,edge='i')
    p('s',21,15,30,11,39,15,39,22,36,27,31,31,29,31,24,27,21,22,edge='i')
    p('m',22,16,30,13,37,16,37,23,34,28,31,30,28,30,24,26,22,21)
    p('l',23,17,29,15,28,23,24,24,23,22)
    l('s',30,21,31,24,29,24)
    l('l',29,22,29,23)
    for sign in (1,-1):
        # Two gold-tipped horns set into each side of the bun.
        poly('h',25,15,20,14,17,11,16,6,20,9,25,8,edge='i')
        poly('t',16,6,20,9,18,11)
        line('g',16,6,18,8)
        line('H',19,11,21,10,23,10,24,9)
        line('t',21,9,20,13)
        line('g',21,10,21,11)
        line('t',24,9,23,13)
        poly('h',27,10,23,7,21,2,25,4,29,5,edge='i')
        poly('t',21,2,25,4,23,6)
        line('g',21,2,23,4)
        line('H',24,6,26,6,28,7)
        line('t',26,5,25,8)
        line('t',24,10,26,12,30,13)
        for x,y in [(25,14),(27,15),(29,16)]:
            line('t',x,12,x,y)
            line('g',x,y,x,y)
        line('t',21,23,19,25,19,28,21,30,23,28,23,26)
        line('g',20,25,20,28,21,29)
        line('H',19,17,20,21)
        for y in range(16,25):
            line('m',23,y,28,y)
        line('3983ba',25,24,25,24)

        # Keep a clear row between the eyelids and brows.
        if state in ('work','2'):
            line('h',23,17,28,18)
            line('i',24,20,28,20)
            line('fffdf3',24,21,28,21)
            line('h',26,21,27,21)
        elif state=='blocked':
            line('h',23,17,26,16,28,16)
            line('i',24,19,28,19)
            for y in (20,21):
                line('fffdf3',24,y,28,y)
                line('h',26,y,26,y)
            line('i',25,22,27,22)
        elif state.startswith('idle') or state=='done':
            line('h',23,17,25,16,28,17)
            y=19 if state=='done' else 21
            line('i',24,20,25,y,27,y,28,20)
        else:
            line('h',23,16,26,16,28,17)
            line('i',23,18,24,19,28,19)
            for y in (20,21):
                line('fffdf3',24,y,28,y)
                line('h',25,y,26,y)
            line('fffdf3',25,20,25,20)
    if state=='blocked':
        p('r',29,26,31,26,31,28,29,28,edge='a')
    elif state=='done':
        p('r',26,26,34,26,31,29,29,29)
        l('l',28,27,32,27)
    elif not state:
        l('r',26,26,28,27,31,27,33,26)
        l('r',29,27,31,27)
        l('a',27,26,32,26)
        l('h',33,26,34,25)
    else:
        l('r',28,27,32,27)

    # One half of the enamel fan, mirrored about its gold spine.
    colors=dict(zip('abcdefghi','33201b ffbf41 05654a 12ad68 13b977 56dd89 ffda68 73e3ff 1555b3'.split()))
    rows=(
        '.....aaa','.....bba','.....abb','...aabcb','..abdefg','.abccdeg',
        '.bcffcdg','.beddefg','.bdccdeg','.bcffcdg','.bfeefcg','.ahidefg',
        '.abffcdg','..abefcg','..abdefg','..abcdeg','..abfcdg','.abddefg',
        '.abccdeg','.bcffcdg','.bfeefcg','aeeddefg','accffcdg','affeefcg',
        'ahiddefg','aiiccdeg','.bcffcdg','.aabdebg','...aabeb','.....abg',
        '......ab','......ab','......ab','......ab',
    )
    for y,row in enumerate(rows,8):
        for x,key in enumerate(row+row[-2::-1],3):
            if key!='.':
                l(colors[key],x,y,x,y)
    p('s',6,47,6,43,8,41,13,41,13,44,10,47,edge='i')
    l('l',7,44,8,42,12,42)
    l('d',9,43,12,43)
    l('m',9,44,12,44)
    l('d',9,45,11,45)


NEW = {
    'wujing': wujing,
    'bailongma': bailongma,
    'nezha': lambda q,s: celestial(q,s,True),
    'erlang': lambda q,s: celestial(q,s,False),
    'niumowang': lambda q,s: beast(q,s,True),
    'tieshan': tieshan,
    'macaque': lambda q,s: beast(q,s,False),
}


def svg(im):
    """Coalesce identical runs vertically and batch rectangles by fill."""
    paths=defaultdict(list)
    active={}
    for y in range(49):
        runs={}
        x=0
        while y<48 and x<48:
            start=x
            color=im.getpixel((x,y))
            while x<48 and im.getpixel((x,y))==color:
                x+=1
            key=(color,start,x-start)
            runs[key]=active.pop(key,y)
        for (color,left,width),top in active.items():
            paths[color].append(f"M{left} {top}h{width}v{y-top}h-{width}z")
        active=runs
    chunks=['<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36" viewBox="0 0 48 48" shape-rendering="crispEdges">']
    for color,commands in paths.items():
        chunks.append('<path fill="#%02x%02x%02x" d="'%color+"".join(commands)+'"/>')
    return "".join(chunks)+"</svg>\n"


def gallery(images, paper):
    strip = Image.new('RGB', (168 * len(images) + 24, 192), paper)
    for i, im in enumerate(images):
        strip.paste(im.resize((144,144), Image.Resampling.NEAREST), (24 + 168*i, 24))
    return strip


def main():
    root = Path(__file__).resolve().parents[1]
    mod = root / 'mods/pilgrims'
    for folder in ('sprites', 'banners'):
        (mod / folder).mkdir(exist_ok=True)
    art = {}
    for name in CAST:
        for rare in ((False,) if name == 'macaque' else (False, True)):
            base = 'wukong-macaque' if name == 'macaque' else name
            if rare:
                base += '-rare'
            for state in POSES:
                key = base + ('-' + state if state else '')
                im = art[key] = paint(name, state, rare)
                (mod / 'sprites' / (key + '.svg')).write_text(svg(im))
                if state in ('blocked', 'done'):
                    im.resize((192,192), Image.Resampling.NEAREST).save(mod / 'banners' / (key + '.png'))

    heroes = [name for name in CAST if name != 'macaque']
    day = gallery([art[n] for n in heroes], '#ecdcb8')
    night = gallery([art[n+'-work'] for n in heroes], '#171827')
    rare = gallery([art[n+'-rare'] for n in heroes] + [art['wukong-macaque']], '#171827')
    day.save(root / 'docs/cast.png')
    rare.save(root / 'docs/rare.png')
    preview = Image.new('RGB', (day.width, day.height * 2))
    preview.paste(day)
    preview.paste(night, (0,day.height))
    preview.save(root / 'layouts/journey-west.png')
    if len(sys.argv) > 1:
        sheet(sys.argv[1])


if __name__ == '__main__':
    main()
