import pygame
import random

pygame.init()

SP_EVENT = pygame.USEREVENT + 1
BG_EVENT = pygame.USEREVENT + 2

BLUE = pygame.Color('blue')
LIGHTBLUE = pygame.Color('lightblue')
DARKBLUE = pygame.Color('darkblue')
WHITE = pygame.Color('white')
YELLOW = pygame.Color('yellow')
RED = pygame.Color('red')
ORAGNE = pygame.Color('orange')

class Sprite(pygame.sprite.Sprite):

    def __init__(self,color,height,width):
        super().__init__()
        self.image = pygame.Surface([width,height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]),random.choice([-1,1])]

    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False

        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True

        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1]= -self.velocity[1]
            boundary_hit = True
        
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SP_EVENT))
            pygame.event.post(pygame.event.Event(BG_EVENT))

    def change_color(self):
        self.image.fill(random.choice([YELLOW,RED,ORAGNE]))
    
def change_bg_color():
    global bg_color
    bg_color = random.choice([BLUE, LIGHTBLUE,DARKBLUE])

all_sprites_list = pygame.sprite.Group()

sp1 = Sprite(WHITE,20,30)
sp1.rect.x = random.randint(0,470)
sp1.rect.y = random.randint(0,370)

all_sprites_list.add(sp1)
screen = pygame.display.set_mode((500,400))
bg_color = BLUE

screen.fill(bg_color)
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        elif event.type == SP_EVENT:
            sp1.change_color()

        elif event.type == BG_EVENT:
            change_bg_color()

    all_sprites_list.update()
    screen.fill(bg_color)
    all_sprites_list.draw(screen)
    pygame.display.flip()
    clock.tick(140)