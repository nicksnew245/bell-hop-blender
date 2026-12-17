"""Drawings for the small hotel. All coordinates are local to the named parent."""
from math import sin, cos, pi
from .ink import Pen, group, path, oval, deform, INK, WHITE
from .motion import arm, LAST, rotate

RED, DARK, LIGHT = 'e8454c', 'a72948', 'ff8060'
GOLD, AMBER, CREAM = 'ffbc34', 'e47724', 'fff1a2'
HAIR, GLOVE, SHADE = '332544', 'fffef6', 'd5d5f0'
TEAL = '18626a'


def lobby():
    p = Pen(group('Lobby', 0))
    p.rect(-3,-3,650,370,'62345a')
    for x in range(0,640,18):
        p.rect(x,0,2,310,'74375a')
    for w,c in [(221,'391e43'),(216,'c46751'),(207,'ffbb65'),(203,'753855')]:
        p.draw([(304+w*cos(i*pi/64),206-w*sin(i*pi/64)) for i in range(65)]
               + [(304-w,311),(304+w,311)], c, 0)
    # Overlapping sky bands sit inside a round window.
    for y in range(8,286,3):
        t = (y-8)/278
        x = (198**2-min(198,max(0,206-y))**2)**.5
        col = ''.join('%02x'%round(a+t*(b-a)) for a,b in zip((245,125,124),(255,217,140)))
        p.rect(304-x,y,2*x,3.5,col)
    p.dot(374,122,49,49,'fff1b3')
    for x,y,r in [(181,77,35),(430,143,35),(370,162,30),(336,90,24)]:
        p.dot(x,y,r,2,'ffe3af')
        p.dot(x+14,y-3,r*.45,4,'ffe3af')
    for i in range(19):
        x = 107+21*i
        h = [53,76,62,95,54][i%5]
        p.rect(x,282-h,23,h,'df796a')
        for yy in range(290-h,281,13):
            p.rect(x+6,yy,4,6,'ffb579')
    for x in (139, 297, 468):
        p.rect(x,103 if x!=297 else 8,6,225,'a95159')
    # Dark wood pigeonholes and keys.
    p.rect(529,12,120,228,'3b233e')
    p.rect(534,17,116,217,'bb6351')
    for x in (541,600):
        for y in (24,93,162):
            p.rect(x,y,52,62,'633047')
            p.rect(x,y,52,9,'492441')
            p.rect(x+17,y+50,18,5,'e89462')
            if (x+y)%3:
                p.dot(x+26,y+15,4,4,'f2ab56')
                p.line([(x+26,y+17),(x+23,y+35)],2,'f5b862')
                p.line([(x+23,y+35),(x+28,y+36)],3,'f5b862')
                p.dot(x+26,y+21,5,6,'8e4852',2,'f5b862')
    for x in (60,556):
        p.rect(x,0,3,68,'372239')
        p.dot(x+1,69,13,19,'ffda80',3,'482240')
        p.draw([(x-22,69),(x-9,46),(x+11,46),(x+24,69)],'357074',3,'462440')
        p.rect(x-21,67,45,4,'fca553')
    for x,y,side in [(50,260,-1),(92,245,1),(48,204,1),(106,220,-1),(20,211,-1),(82,190,-1)]:
        p.draw([(x,y),(x-10*side,y-32),(x-3*side,y-48),(x+15*side,y-34),
                (x+17*side,y-13)],'347773',2,'2b4053')
        p.line([(63,281),(x,y),(x+side*2,y-30)],3,'274256')
    p.draw('28 251 L99 251 L93 286 L35 286','ce6849',3)
    p.rect(29,252,68,8,'ffab59')
    # The desk is split so the free hand can rest on the surface.
    p = Pen(group('Desk', 13))
    p.rect(-2,281,645,87,'16444e')
    p.rect(-2,282,645,19,'feaa66')
    p.rect(-2,300,645,6,'74334a')
    p.rect(0,306,640,5,'ffbb5a')
    for x in range(0,641,32):
        p.draw([(x-16,359),(x,320),(x+16,359)],'24616a',0)
        p.line([(x,365),(x,337)],2,'428080')
    p.line([(0,282),(640,282)],4)
    p.line([(0,288),(640,288)],2,'ffe3a2')
    p.dot(455,289,95,6,'c46752')
    p = Pen(group('Bell stand', 15))
    p.draw('380 284 Q379 266 395 264 L518 264 Q533 265 532 284 Q457 289 380 284',HAIR)
    p.line('388 278 Q456 281 523 278',3,'a66677')
    p.draw('391 268 L397 259 L515 259 L522 268 Q458 273 391 268',AMBER,3)
    p.line('400 265 L513 265',2,GOLD)


def brass():
    shell = group('Flying bell', 20)
    stem = group('Button', 0, shell)
    p = Pen(stem)
    p.draw('-6 24 L-6 5 L6 5 L6 24',AMBER,3)
    p.draw('-14 8 Q-16 0 -8 0 L8 0 Q16 0 14 8 Q12 12 0 12 Q-12 12 -14 8',GOLD,3)
    p.line('-9 4 L1 4',2,CREAM)
    p = Pen(group('Dome', .2, shell))
    p.draw('-62 -5 C-60 -83 59 -83 62 -5',GOLD)
    p.draw('-47 -24 C-21 -47 31 -1 42 -40 Q58 -24 59 -6 L-60 -6 Q-57 -19 -47 -24',AMBER,0)
    p.draw('-50 -12 Q-33 -31 7 -21 Q29 -15 51 -24 Q41 -3 -50 -12',GOLD,0)
    p.line('-43 -32 Q-35 -47 -16 -51',6,CREAM)
    p.dot(-7,-53,3,3,WHITE)
    p.draw('-68 -6 Q-68 -12 -61 -12 L61 -12 Q69 -12 68 -5 Q68 0 62 0 L-62 0 Q-68 0 -68 -6',GOLD,3.5)
    p.line('-58 -8 L-18 -8',2,CREAM)
    return shell, stem


def clerk():
    body = group('Vest', 3)
    p = Pen(body)
    p.draw('-104 109 Q-106 48 -75 16 Q-43 -16 21 -3 Q80 -3 84 112', RED)
    p.draw('-100 105 Q-93 29 -61 28 Q-69 102 79 88 L80 113',DARK,0)
    p.draw('-49 12 L0 71 L40 12',WHITE,3)
    p.draw('-21 37 L1 27 L25 37 L22 54 L0 45 L-20 54',TEAL,3)
    p.dot(0,41,7,7,GOLD,2.4)
    p.line('1 71 L1 110',3)
    for x in (-21,21):
        p.dot(x,83,5,5,GOLD,2)
    p.line('-70 55 Q-74 72 -71 79',3)
    # Separate free hand above desk.
    off = group('Bracing glove', 14)
    p = Pen(off)
    p.draw('-34 7 Q-38 -21 -18 -22 C-13 -31 2 -27 3 -23 Q20 -27 25 -13 Q41 -3 32 6 Q22 13 13 6 Q3 14 -6 7 Q-25 14 -34 7',GLOVE)
    p.line('-6 7 Q-9 1 -6 -7',2.5)
    p.line('13 6 Q16 -2 12 -7',2.5)
    face = group('Head', 6)
    p = Pen(face)
    p.dot(-5,-5,87,78,HAIR,4)
    p.dot(-74,10,24,25,WHITE,4)
    p.line('-85 9 Q-77 4 -72 15',3)
    p.dot(72,10,20,23,WHITE,4)
    p.draw('-73 -4 C-75 -87 74 -95 75 -6 Q85 73 6 77 Q-68 78 -73 -4',WHITE)
    p.draw('-70 1 C-62 53 3 89 63 43 Q47 75 4 75 Q-62 74 -70 1','f2cfbd',0)
    for x in (-43,48):
        p.dot(x,33,10,5,'ffb49b')
    p.draw('-79 4 Q-115 -52 -57 -76 Q-10 -107 52 -71 Q97 -53 75 5 Q62 -8 49 -43 C29 -13 -18 -12 -28 -25 Q-15 -28 -12 -39 Q-28 -25 -54 -25 L-63 0 Q-70 -8 -79 4',HAIR,4)
    p.draw('-76 -39 Q-39 -91 29 -68 Q-10 -70 -32 -52 L-26 -61 Q-51 -48 -49 -45 L-53 -51','665076',0)
    p.line('-72 -20 L-58 -26',5,GOLD)
    p.line('-68 -12 L-56 -18',4,GOLD)
    looks = []
    pupils = []
    for style in ('Smug','Waiting','Shock','Squish','Deadpan'):
        g = group(style, .5, face)
        looks.append(g)
        p = Pen(g)
        for side in (-1,1):
            x = 5+side*30
            if style in ('Waiting','Shock','Deadpan'):
                r = 20 if style=='Waiting' else 24
                p.dot(x,9,r,r,'ffffff',3.6)
                pupil = group('Pupil '+style, .18, g, x, 10)
                pupils.append((pupil,x,style))
                Pen(pupil).dot(0,0,5 if style=='Shock' else 8,7 if style=='Shock' else 10,INK)
                if style=='Deadpan':
                    cover = Pen(group('Lid', .32,g))
                    cover.rect(x-26,-18,52,23,WHITE)
                    cover.line([(x-26,4),(x+26,4)],4)
            elif style=='Smug':
                p.line(f'{x-16} 6 Q{x} 23 {x+16} 6',4)
            else:
                p.line([(x+side*15,-3),(x-side*12,8),(x+side*15,17)],4)
        if style=='Smug':
            p.line('0 37 Q10 47 24 32',3.8)
        elif style=='Shock':
            p.dot(5,45,9,10,'812e49',3)
        elif style=='Squish':
            p.draw('-9 40 Q-10 29 1 30 L18 30 Q28 39 18 41 L-9 40','ffffff',3)
        else:
            p.line('-1 41 L15 41',3.6)
    return body, off, face, looks, pupils


def sleeve():
    # Rounded shapes share one elbow. Lay both contours behind BOTH fills.
    poses = [arm(f) for f in range(1, LAST+1)]
    p = Pen(group('Elbow and sleeve', 5))
    for w in (4, 0):
        for i, name in enumerate(('Upper arm', 'Forearm')):
            shapes = []
            for pose in poses:
                a, b = (complex(*pt) for pt in pose[i:i+2])
                axis = (b-a)/abs(b-a)
                r, s = ((24,19),(19,15))[i]
                pts = []
                for center, d, size in ((b,axis,s),(a,-axis,r)):
                    for j in range(17):
                        t = j*pi/16
                        z = center + size*d*complex(sin(t),-cos(t))
                        pts.append((z.real,z.imag))
                shapes.append(pts)
            ob = p.mesh(name+(' edge' if w else ''), shapes[0], INK if w else RED, w)
            deform(ob, shapes, w)
    creases = []
    for _, e, w, _, _ in poses:
        start = complex(*e)
        direction = complex(*w) - start
        direction /= abs(direction)
        pts = [start + direction*z for z in (-3-17j, 1-15j, 8-14j, 3-13j, -2-14j)]
        creases.append([(z.real,z.imag) for z in pts])
    deform(p.mesh('Fold', creases[0], DARK), creases)
    cuff = group('Cuff', 10)
    p = Pen(cuff)
    p.draw('-30 -22 L4 -18 Q8 0 4 18 L-30 22 Q-35 0 -30 -22',DARK,3.5)
    p.line('-22 -19 Q-26 0 -22 19',5,GOLD)
    p.dot(-10,2,4,4,GOLD,1.8)
    return cuff


def glove():
    # The tip of the pointing finger is the bottom of the second curve.
    closed = ('-9 -13 C6 -20 17 -24 35 -23 C69 -24 93 34 78 34 '
              'C66 34 62 6 43 3 C62 13 55 32 40 27 '
              'C42 38 18 41 13 28 C3 25 -3 15 -9 13')
    opened = ('-9 -13 C13 -27 22 -54 32 -44 C42 -37 28 -25 36 -22 '
              'C74 -53 84 -33 52 -12 C99 -23 98 3 53 6 '
              'C82 19 68 38 42 25 C23 29 10 22 -9 13')
    hand = group('Hand', 9)
    p = Pen(hand)
    keys = []
    for tag, start, end, color, width, loop in [
        ('Glove', closed, opened, GLOVE, 0, True),
        ('Glove line', closed, opened, INK, 3.8, True),
        ('Thumb crease', '8 -6 Q25 -17 36 1 Q39 16 20 10',
         '11 -10 Q20 -12 25 -4 Q32 3 29 11', INK, 2.8, False),
        ('Folded fingers', '40 27 Q34 26 30 21', '35 14 Q40 15 43 15', INK, 2.5, False)
    ]:
        obj = p.mesh(tag, start, color, width, loop)
        from .ink import geometry
        obj.shape_key_add(name='Point')
        k = obj.shape_key_add(name='Spread', from_mix=False)
        coords, _ = geometry(end, width, loop)
        assert len(coords)==len(k.data)
        k.data.foreach_set('co', [v for point in coords for v in point])
        keys.append(k)
    return hand, keys
