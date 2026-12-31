"""Vera, a fictional baker. Character assets take local coordinates in every view."""
from .marca import (begin,layer,sign,grain,wide,italic,note,body,box,circle,ellipse,
                    path,poly,typeface,line,transform,K,C,Y,R,D)

SKIN='#f19159'
FORE='#ffa76a'
SHADE='#bf4329'
HAIR='#281122'

def face(x,y,s,rest=False):
    def p(cmd,c=HAIR,stroke=None,w=6):
        path(transform(cmd,x,y,s),c,stroke,w*s)
    def e(u,v,a,b,t):
        ellipse(x+u*s,y+v*s,a*s,b*s,t)
    layer('Vera · pelo recogido y pañuelo')
    e(125,192,119,99,HAIR)
    e(90,254,85,75,HAIR)
    e(66,156,70,77,HAIR)
    p('M5 162 Q49 77 149 157 M11 231 Q81 168 169 207 M73 301 Q46 231 151 233',None,D,9)
    p('M130 229 L62 70 Q81 31 158 128 Q151 39 205 16 L200 191Z',Y)
    p('M115 304 C98 124 294 -38 482 44 Q592 74 585 244 L504 404 L231 515 Q112 473 115 304Z')
    p('M126 359 Q141 118 406 28 Q274 20 167 145 Q96 221 126 359Z',R)
    p('M230 128 Q303 66 375 52 M189 246 Q191 196 273 123',None,Y,8)
    layer('Vera · cuello, pómulo y plano de nariz')
    p('M244 337 L420 421 L423 514 L563 587 L260 714 L132 536 Q247 494 244 337Z',SKIN,HAIR,8)
    p('M251 368 Q269 478 420 551 L429 407Z',SHADE)
    p('M438 105 Q523 112 550 201 Q558 253 587 281 L623 320 Q637 344 573 345 L555 376 L542 414 Q516 509 425 472 Q315 444 289 355 C212 399 176 298 225 270 Q251 253 294 291 L342 255 Q399 209 438 105Z',FORE,HAIR,9)
    p('M238 275 Q278 258 296 312 Q330 297 347 275 Q315 368 469 470 Q314 435 289 355 Q243 383 222 343Z',SKIN)
    p('M241 302 Q254 285 282 327 M432 207 Q468 183 516 211',None,HAIR,12)
    p('M428 232 Q469 216 511 259 Q463 288 428 232Z',C)
    e(487,248,13,19,HAIR)
    p('M415 224 Q468 219 516 258',None,HAIR,11)
    if rest:
        p('M424 220 L522 229 L526 280 L427 287Z',FORE)
        p('M419 242 Q462 277 511 246',None,HAIR,10)
    p('M573 345 Q549 338 532 354',None,SHADE)
    p('M484 370 Q522 404 555 376 Q539 438 484 370Z',D)
    p('M482 370 Q518 402 554 377',None,HAIR,6)
    e(395,319,54,26,'#ed7042')
    for u,v in [(354,312),(378,293),(399,307),(444,313),(417,286),(463,301)]:
        e(u,v,4,4,K)
    e(275,361,17,25,Y)
    e(275,362,6,11,D)
    layer('Chaqueta y tirantes')
    p('M-60 918 Q-49 568 156 516 Q272 653 426 513 Q653 566 750 1030 L-60 1030Z',C,HAIR,9)
    p('M149 508 Q194 611 245 721 L219 821 L117 540Z M442 504 L507 540 L543 751 L494 748Z',D)
    p('M208 670 L540 648 L624 957 L218 958Z',D)
    p('M71 598 Q133 571 158 770 M215 714 L535 689',None,K,6)
    e(247,695,11,11,Y)

def bread(x,y,s):
    layer('Hogaza · corteza, greñas y base')
    def p(cmd,c,stroke=None,w=5):path(transform(cmd,x,y,s),c,stroke,w*s)
    p('M0 168 C4 27 206 -29 353 31 Q490 89 446 197 Q352 254 132 239 Q17 228 0 168Z','#d56a23',HAIR,8)
    p('M3 174 Q95 215 229 212 Q396 210 454 163 Q447 206 398 217 Q185 286 22 207Z','#913923')
    for i in range(3):
        d=transform('M0 134 Q18 18 134 10 Q44 62 0 134Z',84+87*i,14+abs(i-1)*21,.96)
        p(d,Y)
    for u,v in [(26,142),(219,61),(362,128),(281,163),(230,178),(100,177),(323,77),(407,157)]:
        circle(x+u*s,y+v*s,4*s,C)

def carry(x,y,s):
    def p(cmd,c,edge=None,w=6):path(transform(cmd,x,y,s),c,edge,w*s)
    layer('Brazo y pulgar detrás de la hogaza')
    p('M278 314 L354 194 L495 148 L540 298 L353 394Z',SKIN,HAIR)
    p('M495 659 Q391 518 563 333 L662 311 L743 401 Q695 551 614 645Z',C,HAIR,7)
    p('M600 286 Q626 202 682 182 L736 179 L756 317 L686 410Z',SHADE,HAIR)
    bread(x+269*s,y+10*s,s)
    layer('Agarre y dedos delanteros')
    p('M-80 403 Q99 354 291 259 Q371 245 414 213 L485 155 Q502 140 516 157 Q531 176 480 217 L570 174 Q604 167 605 200 Q643 181 643 219 Q649 237 625 249 Q644 263 616 290 L501 362 Q477 379 362 395 L41 580Z',FORE,HAIR,8)
    p('M605 200 L521 249 M626 247 L539 285 M480 217 L443 243 M411 341 Q476 318 497 301',None,HAIR,6)
    p('M698 206 Q679 199 685 179 Q688 167 703 170 L785 194 Q827 203 826 245 Q851 379 693 396 L620 416 L559 345 L655 306 Q704 279 698 206Z',SKIN,HAIR,8)
    p('M698 206 L766 226 M703 241 L765 260 M690 279 L742 294',None,HAIR,6)
    p('M-83 397 L166 309 Q271 368 256 481 L58 557 L-49 550Z',C,HAIR,8)
    p('M517 367 L556 322 Q606 373 717 380 L708 428 Q543 412 517 367Z',C,HAIR,6)
    p('M144 332 Q224 397 213 481 M787 228 L799 254',None,D)

def cover():
    begin(K)
    layer('Luz del horno')
    circle(572,849,476,Y)
    face(13,333,1.04)
    carry(66,856,1.10)
    layer('Turno de madrugada')
    wide('Vera ya',53,163,156,C)
    italic('está de pie.',125,311,147,C)
    sign(850,65,Y,.52)

def early():
    begin(Y)
    note('EN EL OBRADOR',51,116,50)
    typeface('04:10',34,428,315,K,'heavy',-22)
    body('Tu pan pasa por sus manos.',60,569,68)
    layer('Mesa de trabajo')
    box(0,707,1080,643,D)
    carry(-23,666,1.265)
    sign(853,61)

def rest():
    begin(C)
    face(117,15,1.18,True)
    layer('Hora de la pausa')
    box(0,860,1080,490,K)
    body('A las ocho te toca a ti.',55,985,79,C)
    italic('Y a Vera,',51,1128,137,Y)
    italic('el desayuno.',52,1285,145,Y)
    sign(847,65,K,.53)

PAGES=[cover,early,rest]
