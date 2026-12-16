"""A Rose for You — Python/Pygame version.
Controls: SPACE replay, ESC pause/resume, Q quit.
"""
import math
import pygame

pygame.init()
W, H = 720, 1280
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("A Rose for You — Couple Animation")
clock = pygame.time.Clock()
font = pygame.font.SysFont("georgia", 35, italic=True)
small = pygame.font.SysFont("arial", 14)
BG = (5, 4, 11)
LAV = (218, 174, 229)
PINK = (238, 190, 231)

# Full-body profile silhouettes, deliberately smooth and simple like the reference.
BOY = [
    (206,390),(194,363),(196,338),(216,319),(244,310),(270,323),(285,348),(281,370),
    (264,390),(250,420),(216,421),(181,439),(158,480),(147,574),(140,713),(145,842),
    (145,1020),(145,1116),(121,1141),(111,1153),(126,1161),(198,1161),(212,1152),
    (196,1117),(196,1025),(207,843),(219,1025),(222,1117),(202,1140),(193,1152),
    (208,1161),(289,1161),(304,1151),(282,1110),(274,1025),(282,839),(291,723),
    (284,617),(296,625),(320,637),(354,623),(391,593),(408,581),(406,568),(394,560),
    (383,563),(354,582),(320,581),(310,548),(299,482),(286,466),(253,484),(211,483),(181,468)
]
GIRL = [
    (492,405),(465,399),(445,378),(440,350),(444,325),(462,303),(490,294),(518,305),
    (538,329),(540,353),(531,380),(520,390),(546,415),(559,451),(573,500),(575,565),
    (563,639),(561,674),(583,746),(610,842),(646,971),(650,991),(640,1007),
    (619,1015),(575,1028),(512,1028),(471,1015),(450,1007),(444,991),(449,972),
    (470,899),(481,850),(487,805),(481,764),(463,699),(461,668),(468,566),(455,518),
    (440,500),(407,459),(398,448),(399,436),(408,429),(420,430),(438,439),(473,479),
    (493,491),(510,486),(530,470),(537,448),(531,426),(501,407)
]
BOY_DETAILS = [[(202,346),(204,324),(225,311),(251,313),(272,326),(282,359),(263,348),(245,350),(228,364),(207,363)],
               [(181,468),(211,483),(253,484),(286,466)],[(207,610),(232,622),(260,623),(290,609)]]
GIRL_DETAILS = [[(446,346),(447,314),(474,294),(504,299),(530,315),(539,356),(520,339),(492,339),(469,358),(446,356)],
                [(535,329),(560,330),(575,352),(566,380),(552,402),(539,407)],
                [(481,693),(498,724),(506,804),(495,884)],[(550,691),(548,773),(575,870),(602,955)]]

def gradient_polygon(points, top=(220,170,230), bottom=(126,148,195)):
    mask = pygame.Surface((W, H), pygame.SRCALPHA)
    pygame.draw.polygon(mask, (255,255,255,255), points)
    grad = pygame.Surface((W, H), pygame.SRCALPHA)
    for y in range(H):
        t = y / H
        c = tuple(round(top[i]*(1-t)+bottom[i]*t) for i in range(3))
        pygame.draw.line(grad, (*c, 245), (0,y), (W,y))
    grad.blit(mask, (0,0), special_flags=pygame.BLEND_RGBA_MULT)
    screen.blit(grad, (0,0))
    pygame.draw.polygon(screen, LAV, points, 2)

def glow_line(points, color=LAV, width=3):
    glow = pygame.Surface((W,H), pygame.SRCALPHA)
    pygame.draw.lines(glow, (*color, 32), False, points, width+12)
    pygame.draw.lines(glow, (*color, 70), False, points, width+6)
    pygame.draw.lines(glow, (*color, 230), False, points, width)
    screen.blit(glow, (0,0))

def draw_boy(elapsed):
    if elapsed < 8.2:
        progress = min(1, max(0, (elapsed-1.1)/4.5))
        count = max(2, int(len(BOY)*progress))
        glow_line(BOY[:count])
        for path in BOY_DETAILS:
            p = min(1, max(0, (elapsed-1.8)/4.5))
            glow_line(path[:max(2,int(len(path)*p))], PINK, 2)
    else:
        gradient_polygon(BOY)
        for path in BOY_DETAILS:
            glow_line(path, PINK, 2)

def draw_girl(elapsed):
    if elapsed < 8.8:
        progress = min(1, max(0, (elapsed-2.4)/4.8))
        count = max(2, int(len(GIRL)*progress))
        glow_line(GIRL[:count], PINK)
    else:
        gradient_polygon(GIRL, (226,174,231), (126,153,198))
        for path in GIRL_DETAILS:
            glow_line(path, PINK, 2)

def draw_rose(elapsed):
    if elapsed < 7:
        return
    alpha = min(1, (elapsed-7)/1.2)
    x = 390 + (10 * max(0, min(1,(elapsed-10.6)/1.8)))
    layer = pygame.Surface((W,H), pygame.SRCALPHA)
    stem_end = (x+3, 704)
    pygame.draw.line(layer, (*PINK, int(245*alpha)), (x,580), stem_end, 4)
    pygame.draw.ellipse(layer, (168,143,203,int(235*alpha)), (x-30,638,30,22))
    pygame.draw.ellipse(layer, (168,143,203,int(235*alpha)), (x+1,660,30,22))
    # layered petals
    pygame.draw.ellipse(layer, (221,139,211,int(245*alpha)), (x-25,535,45,43))
    pygame.draw.ellipse(layer, (241,180,229,int(245*alpha)), (x-10,525,38,43))
    pygame.draw.ellipse(layer, (201,121,198,int(245*alpha)), (x-2,540,36,35))
    pygame.draw.ellipse(layer, (246,197,235,int(245*alpha)), (x-12,542,24,24))
    screen.blit(layer,(0,0))
    glow_line([(x-20,556),(x-8,537),(x+8,535),(x+23,550)], PINK, 2)

def draw_scene(elapsed):
    screen.fill(BG)
    # subtle, sparse pin lights
    for x,y in [(142,295),(584,277),(103,820),(620,795)]:
        pygame.draw.circle(screen,(100,79,121),(x,y),2)
    draw_boy(elapsed)
    draw_girl(elapsed)
    draw_rose(elapsed)
    if elapsed > 10:
        glow_line([(100,1195),(360,1200),(620,1195)], (157,132,183), 2)
    if elapsed > 12.5:
        alpha = min(255, int((elapsed-12.5)*180))
        for i, text in enumerate(("I Had No Words,", "So I Gave You A Rose.")):
            surf = font.render(text, True, (221,184,231))
            surf.set_alpha(alpha)
            screen.blit(surf, surf.get_rect(center=(360,170+i*54)))
        if elapsed > 13.4:
            glow_line([(205,265),(315,265)], PINK, 2)
            glow_line([(405,265),(515,265)], PINK, 2)
    pygame.display.flip()

start = pygame.time.get_ticks()
pause_started = None
paused_total = 0
running = True
while running:
    now = pygame.time.get_ticks()
    elapsed = ((pause_started if pause_started is not None else now) - start - paused_total) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False
            elif event.key == pygame.K_SPACE:
                start = pygame.time.get_ticks()
                paused_total = 0
                pause_started = None
            elif event.key == pygame.K_ESCAPE:
                if pause_started is None:
                    pause_started = pygame.time.get_ticks()
                else:
                    paused_total += pygame.time.get_ticks() - pause_started
                    pause_started = None
    draw_scene(elapsed)
    clock.tick(60)
pygame.quit()
