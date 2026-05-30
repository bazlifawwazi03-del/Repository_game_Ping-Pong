from pygame import *
'''Required classes'''
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, wight, height):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (wight, height))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y


    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update_r(self):
        pass
    def update_l(self):
        pass



back = (200, 255, 255) # RGB BACKGROUND
win_width = 600
win_height = 500
window = display.set_mode((win_width, win_height))
window.fill(back)


game = True
finish = False
clock = time.Clock()
FPS = 60


racket1 = Player('Racket.png', 30, 200, 4, 50, 150)
racket2 = Player('Racket1.png', 520, 200, 4, 50, 150)
ball = GameSprite('RENDANG.jpg', 200, 200, 4, 50, 50)


while game:
    for e in event.get():
        if e.type == QUIT:
            GAME = False

    if finish != True:
        window.fill(back)
        racket1.update_l()
        racket2.update_r()

        racket1.reset()
        racket2.reset()
        ball.reset()


    display.update()
    clock.tick(FPS)
