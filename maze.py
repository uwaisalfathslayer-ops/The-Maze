from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        # if keys[K_a] and self.rect.x > 5:
        #     self.rect.x -= self.speed
        # if keys [K_d] and self.rect.x < win_width - 80:
        #     self.rect.x += self.speed
        # if keys [K_w] and self.rect._y > 5:
        #     self.rect.y += self.speed
        # if keys[K_s] and self.rect.y < win_height - 80: 
        #     self.rect.y -= self.speed
        
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 80: 
            self.rect.y += self.speed

class Enemy(GameSprite):
    direction = 'left'
    def update(self):
        if self.rect.x <= 470:
            self.direction = 'right'
        if self.rect.x >= win_width - 85:
            self.direction = 'left'
        
        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.wall_width = wall_width
        self.wall_height = wall_height
        self.image = Surface((self.wall_width, self.wall_height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption('Backroom Level 949 but FNF')
background = transform.scale(image.load('background.jpg'), (win_width, win_height))

mystery = Player('hero.png', 5, win_height - 80, 4)
spike = Enemy('cyborg.png', win_width - 80, 280, 5)
earth = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)

w1 = Wall(154, 205, 50, 100, 20, 450, 10)
w2 = Wall(154, 205, 50, 100, 480, 300, 10)
w3 = Wall(154, 205, 50, 100, 40, 40, 380)
#        c1,    c2,  c3,  x,  y,  w,   h

game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
f = font.Font(None, 70)
win = f.render('GG! You escaped', True, (78, 1, 213))
lose = f.render('Practice again Noob', True, (251, 1, 10))

mixer.init()
# Ensure these files exist in your folder
# mixer.music.load('inst.ogg')
# mixer.music.play()
# kick = mixer.Sound('fnf-bf.mp3')
# winner = mixer.Sound('fnaf-1-win.mp3')

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.blit(background, (0, 0))
        mystery.update()
        spike.update()
        
        mystery.reset()
        spike.reset()
        earth.reset()

        w1.draw_wall()
        w2.draw_wall()
        w3.draw_wall()

        if sprite.collide_rect(mystery, spike) or sprite.collide_rect(mystery, w1) or sprite.collide_rect(mystery, w2) or sprite.collide_rect(mystery, w3):
            finish = True
            window.blit(lose, (200, 200))
            # kick.play()
        
        if sprite.collide_rect(mystery, earth):
            finish = True
            window.blit(win, (200, 200))
            # winner.play()

    display.update()
    clock.tick(FPS)