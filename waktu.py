import pygame 
import time 
from random import randint

pygame.init()
 
warna_background = (200, 255, 255)
background = pygame.display.set_mode((500, 500))
background.fill(warna_background)
jam = pygame.time.Clock()

class area():
    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color
    def color(self,newcolor):
        self.fill_color = newcolor
    def fill(self):
       pygame.draw.rect(background, self.fill_color, self.rect)
    def outline(self, frame_color, thickness):
       pygame.draw.rect(background, frame_color, self.rect, thickness)
    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)
class label(area):
    def set_text(self, text, fsize=12, text_color=(0, 0, 0)):
        self.image = pygame.font.SysFont('verdana', fsize).render(text, True, text_color)


    def draw(self, shift_x, shift_y):
        self.fill()
        background.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))


LIGHT_GREEN = (200, 255, 200)
LIGHT_RED = (250, 128, 114)
RED =  (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
DARK_BLUE = (0, 0, 100)
BLUE = (80, 80, 255)
cards = []
num_cards = 4

x = 70

start_time = time.time()
cur_time = start_time

time_text = label(0, 0, 0, 50, (255, 255, 255))
time_text.set_text('Time : ', 32, (0, 0,0))
time_text.draw(20, 20)

timer = label(0, 0, 0, 50, (255, 255, 255))
timer.set_text('', 32, (0, 0,0))
timer.draw(130, 20)


score_text = label(0, 0, 0, 50, (255, 255, 255))
score_text.set_text('Score : ', 32, (0, 0,0))
score_text.draw(20, 60)


score = label(0, 0, 0, 50, (255, 255, 255))
score.set_text('', 32, (0, 0,0))

score.draw(140, 60)

for i in range(num_cards):
    new_card = label(x, 170, 70, 100, YELLOW)
    new_card.outline(BLUE, 10)
    new_card.set_text('KLIK', 32)
    cards.append(new_card)
    x = x + 100

wait = 0

poin = 0

while True:
    if wait == 0:
        wait = 20
        click = randint(1, num_cards)
        for i in range (num_cards):
            cards [i].color(YELLOW)
            if (i + 1) == click:
                cards [i].draw(10, 40)
            else:
                cards[i].fill()
    else:
        wait -= 1 





    for event in pygame.event.get():
       if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
           x, y = event.pos
           for i in range(num_cards):
               
               if cards[i].collidepoint(x,y):
                   if i + 1 == click: 
                       cards[i].color(GREEN)
                       poin += 1
                   else: 
                       cards[i].color(RED)
                       poin -= 1

                   cards[i].fill()
                   score.set_text(str(poin), 32, (0, 0,0))
                   score.draw(140, 60)

       elif event.type == pygame.QUIT:
            pygame.quit()
            exit()

    new_time = time.time()

    if new_time - cur_time >= 11:
       win = label(0, 0, 500, 500, (255, 255, 255))
       win.set_text('Waktu habis!', 60, DARK_BLUE)
       win.draw(110, 180)
       break

    if int(new_time) - int(cur_time) == 1:
        timer.set_text(str(int(new_time) - int(start_time)), 32, (0, 0,0))
        timer.draw(130, 20)
        cur_time = new_time


    if poin >= 5:
        win = label(0, 0, 500, 500, LIGHT_GREEN)
        win.set_text('Kamu Menang!', 60, DARK_BLUE)
        win.draw(140, 180)
        resul_time = label(90, 230, 250, 250, LIGHT_GREEN)
        resul_time.set_text('Waktu: ' + str(int(new_time - start_time)) + ' detik', 32, DARK_BLUE)
        resul_time.draw(0, 0)
    pygame.display.update()
    jam.tick(40)
pygame.display.update()
