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
       if self.rect.x <= 395:
           self.direction = "right"
       if self.rect.x >= win_width - 45:
           self.direction = "left"
       if self.direction == "left":
           self.rect.x -= self.speed
       else:
           self.rect.x += self.speed
class Enemy1(GameSprite):
   direction = "left"
   def update(self):
       if self.rect.x <= 5:
           self.direction = "right"
       if self.rect.x >= win_width - 565:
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

#RESTART GAME FUNCTION
def restart_game():
    global finish

    # Posisi awal player
    player.rect.x = 5
    player.rect.y = win_height - 80

    # Posisi awal monster
    monster.rect.x = win_width - 80
    monster.rect.y = 340
    monster.direction = "left"

    # Posisi awal monster 1
    monster1.rect.x = win_width - 620
    monster1.rect.y = 120
    monster1.direction = "left"

    finish = False



#Adegan permainan:
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze")
background = transform.scale(image.load("background2.png"), (win_width, win_height))



#Karakter permainan:
#(player_image, player_x, player_y, size_x, size_y, player_speed)
player = Player('dante.png', 5, win_height - 80, 40,55, 4)
monster = Enemy('Enemy.png', win_width - 80, 340, 40, 40 ,2)
monster1 = Enemy1('Enemy.png', win_width - 620, 120 , 40, 40, 2)
#monster1 = Enemy('cyborg.png', win_width - 620, 280 , 2)
final = GameSprite('Golden bough.png', win_width - 120, win_height - 80,90,60, 0)

#Wall(color1,color2,color3, wall_x, wall_y,wall_width ,wall_height)
w1 = Wall(189, 39, 39, 100, 5 , 590, 5) #tembok paling atas
w2 = Wall(246, 224, 210, 5, 40 , 5, 365) #tembok paling kiri
w3 = Wall(189, 39, 39, 395, 240 , 5, 300)#tembok disebelah kanannya tembok paling kiri
w4 = Wall(246, 224, 210, 60, 172 , 540, 5)#tembok ditengah
w5 = Wall(189, 39, 39, 450, 172 , 5, 160)#tembok disebelah kirinya tembok paling kanan
w6 = Wall(246, 224, 210, 690, 5 , 5, 400)#tembok paling kanan
#additional walls
w7 = Wall(246, 224, 210,5, 400, 300, 5)
w8 = Wall(189, 39, 39, 300, 360, 5, 40)
w9 = Wall(189, 39, 39, 100 ,5 , 5 , 40)
w10 = Wall(189, 39, 39, 5, 40, 100, 5)
w11 = Wall(189, 39, 39, 170, 75, 60, 5)
w12 = Wall(189, 39, 39, 170, 75, 5, 100)
w13 = Wall(189, 39, 39, 230, 75, 5, 100)
w14 = Wall(189, 39, 39, 260, 290, 135, 5)
w15 = Wall(189, 39, 39, 80, 290, 135, 5)
w16 = Wall(189, 39, 39, 60, 235, 20, 5)
w17 = Wall(189, 39, 39, 80, 235, 5, 60)
w18 = Wall(102, 87, 87, 125, 180, 45, 50)
w19 = Wall(189, 39, 39, 215, 240, 5, 55)
w20 = Wall(189, 39, 39, 215, 240, 40, 5)
w21 = Wall(189, 39, 39, 255, 240, 5, 55)
w22 = Wall(102, 87, 87, 305, 180, 45, 50)
w23 = Wall(189, 39, 39, 310, 80, 100, 5)
w24 = Wall(189, 39, 39, 310, 5, 5, 80)
w25 = Wall(189, 39, 39, 410, 5, 5, 80)
w26 = Wall(189, 39, 39, 500, 75, 60, 5)
w27 = Wall(189, 39, 39, 500, 75, 5, 100)
w28 = Wall(189, 39, 39, 560, 75, 5, 100)
w29 = Wall(189, 39, 39, 450, 400, 245, 5)

game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
font1 = font.Font(None, 70)
font2 = font.Font(None, 20)
win = font1.render('YOU WIN!', True, (255, 215, 0))
lose = font1.render('YOU LOSE!', True, (180, 0, 0))
text_restart = font2.render("Press R to Restart", True, (255, 255, 255))

#musik
mixer.init()
mixer.music.load('BGM.mp3')
mixer.music.play(-1)
mixer.music.set_volume(0.25)
money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

while game:
   for e in event.get():
        
       
        if e.type == QUIT:
           game = False
    
        if e.type == KEYDOWN:
            if e.key == K_r and finish:
                restart_game()
  
   if finish != True:
       window.blit(background,(0, 0))
       text = font2.render("Watch out for the walls! ", 1 , (255, 255, 255))
       window.blit(text, (10,420))
       text1 = font2.render("Expert path ", 1 , (255,255,255))
       surface= Surface((100, 30))
       surface.fill((0,0,0))
       surface.blit(text1 ,Rect(0, 0, 10, 10))
       surface.set_alpha(100)
       window.blit(surface ,Rect(200, 200,200,200))


       player.update()
       monster.update()
       monster1.update()
      
       player.reset()
       monster.reset()
       monster1.reset()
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
       w11.draw_wall()
       w12.draw_wall()
       w13.draw_wall()
       w14.draw_wall()
       w15.draw_wall()
       w16.draw_wall()
       w17.draw_wall()
       w18.draw_wall()
       w19.draw_wall()
       w20.draw_wall()
       w21.draw_wall()
       w22.draw_wall()
       w23.draw_wall()
       w24.draw_wall()
       w25.draw_wall()
       w26.draw_wall()
       w27.draw_wall()
       w28.draw_wall()
       w29.draw_wall()
       walls = [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27, w28, w29]
       if sprite.collide_rect(player, monster) or sprite.collide_rect(player, monster1) or any(sprite.collide_rect(player, wall) for wall in walls):
            finish = True
            window.blit(lose, (200, 200))
            window.blit(text_restart, (270, 320))
            kick.play()
       if sprite.collide_rect(player, final):
           finish = True
           window.blit(win, (200, 200))
           window.blit(text_restart, (270, 320))
           money.play()

   display.update()
   clock.tick(FPS)
