from pygame import *

player = image.load('dante.png')
obstacle = "Enemy.png"
#kelas induk untuk sprite
class GameSprite(sprite.Sprite):
   #konstruktor kelas
   def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
       sprite.Sprite.__init__(self)
       if isinstance(player_image, str):
           loaded_image = image.load(player_image)
       else:
           loaded_image = player_image

       # setiap sprite harus menyimpan properti image - gambar
       self.image = transform.scale(image.load(player_image), (size_x, size_y))
       self.speed = player_speed
       # setiap sprite harus menyimpan properti rect - persegi panjang di mana sprite tersebut dituliskan
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y


   def reset(self):
       window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
   def update(self):
       keys = key.get_pressed()
       if keys[K_a] and self.rect.x > 5:
           self.rect.x -= self.speed
       if keys[K_d] and self.rect.x < win_width - 80:
           self.rect.x += self.speed
       if keys[K_w] and self.rect.y > 5:
           self.rect.y -= self.speed
       if keys[K_s] and self.rect.y < win_height - 80:
           self.rect.y += self.speed

class Enemy(GameSprite):
   direction = "left"
   def update(self):
       if self.rect.x <= 460:
           self.direction = "right"
       if self.rect.x >= win_width - 85:
           self.direction = "left"
       if self.direction == "left":
           self.rect.x -= self.speed
       else:
           self.rect.x += self.speed

class Wall(sprite.Sprite):
   def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
       super().__init__()
       self.color_1 = color_1
       self.color_2 = color_2
       self.color_3 = color_3
       self.width = wall_width
       self.height = wall_height
       # picture of the wall — a rectangle of the desired size and color
       self.image = Surface((self.width, self.height))
       self.image.fill((color_1, color_2, color_3))
       # each sprite must store a rect property
       self.rect = self.image.get_rect()
       self.rect.x = wall_x
       self.rect.y = wall_y
   def draw_wall(self):
       window.blit(self.image, (self.rect.x, self.rect.y))
       #draw.rect(window, (self.color_1, self.color_2, self.color_3), (self.rect.x, self.rect.y, self.width, self.height))


#Adegan permainan:
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load("background2.png"), (win_width, win_height))


#Karakter permainan:
#(player_image, player_x, player_y, size_x, size_y, player_speed)
player = Player('dante.png', 5, win_height - 80, 40,55, 4)
monster = Enemy('Enemy.png', win_width - 80, 280, 40, 40 ,2)
#monster1 = Enemy('cyborg.png', win_width - 620, 280 , 2)
final = GameSprite('treasure.png', win_width - 120, win_height - 80,50,40, 0)
#Wall(color1,color2,color3, wall_x, wall_y,wall_width ,wall_height)
w1 = Wall(189, 39, 39, 100, 5 , 590, 5) #tembok paling atas
w2 = Wall(242, 240, 80, 5, 70 , 5, 310) #tembok paling kiri
w3 = Wall(189, 39, 39, 395, 240 , 5, 300)#tembok disebelah kanannya tembok paling kiri
w4 = Wall(242, 240, 80, 120, 172 , 480, 5)#tembok ditengah
w5 = Wall(189, 39, 39, 450, 120 , 5, 300)#tembok disebelah kirinya tembok paling kanan
w6 = Wall(242, 240, 80, 690, 5 , 5, 400)#tembok paling kanan
#additional walls
w7 = Wall(255,255,255 ,5, 380, 280, 5)
w8 = Wall(255,255,255, 120, 380, 10, 5)
w9 = Wall(255,255,255, 100 ,5 , 5 , 60)
w10 = Wall(255,255,255, 5, 70, 100, 5)
game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
font = font.Font(None, 70)
win = font.render('YOU WIN!', True, (255, 215, 0))
lose = font.render('YOU LOSE!', True, (180, 0, 0))

#musik
mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()
money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

while game:
   for e in event.get():
       if e.type == QUIT:
           game = False
  
   if finish != True:
       window.blit(background,(0, 0))
       player.update()
       monster.update()
       #monster1.update()
      
       player.reset()
       monster.reset()
       #monster1.reset()
       final.reset()

       w1.draw_wall()
       w2.draw_wall()
       w3.draw_wall()
       w4.draw_wall()
       w5.draw_wall()
       w6.draw_wall()
       w7.draw_wall()
       w8.draw_wall()
       w9.draw_wall()
       w10.draw_wall()
       walls = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10]
       if sprite.collide_rect(player, monster) or any(sprite.collide_rect(player, wall) for wall in walls):
            finish = True
            window.blit(lose, (200, 200))
            kick.play()
       if sprite.collide_rect(player, final):
           finish = True
           window.blit(win, (200, 200))
           money.play()

   display.update()
   clock.tick(FPS)
