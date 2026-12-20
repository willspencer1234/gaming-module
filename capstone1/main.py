import pgzrun
import random
WIDTH = 800
HEIGHT = 600
score = 0
lives = 1
bg=Actor("sbg")
bg.pos=(400,300)
c=Actor("crystals")
c.pos=(random.randint(0,800),0)
a=Actor("asteroid2")
a.pos=(random.randint(0,800),0)
spaceship=Actor("spaceship.2")
spaceship.pos=(400,500)
speed = 5
aspeed = 4
cspeed = 4
G=False
WIN=False
def draw():
    screen.clear()
    bg.draw()
    spaceship.draw()
    a.draw()
    screen.draw.text("score:"+str(score),(750,75),color = "white",fontsize = 20)
    screen.draw.text("lives:"+str(lives),(50,75),color = "white",fontsize = 20)
    if G:
        screen.draw.text("GAME OVER",(100,50),color = "red",fontsize = 50)
    if WIN:
        screen.draw.text("WIN",(100,50),color = "green",fontsize = 50)
def update():
    global score
    global lives
    global G
    global WIN
    if G:
        return
    if WIN:
        return
    if spaceship.colliderect(c):
        score = score + 1
        c.pos = (random.randint(0,800),0)
    if a.top > HEIGHT:
        a.pos = (random.randint(0,800))
    if score == 5:
        WIN = True
        clock.schdule(restart_game,5,0)
        return
    if spaceship.colliderect(a):
        lives = lives - 1
        a.pos = (random.randint(0,800),0)
    if lives == 0:
        G = True
        clock.schdule(restart_game,5,0)
        return
    if keyboard.right:
        spaceship.x = spaceship.x + speed
    if keyboard.left:
        spaceship.x = spaceship.x - speed
    spaceship.left = max(0,spaceship.left)
    spaceship.right = min(800,spaceship.right)
    def restart_game():
        global lives
        global score
        global G
        global WIN
        score = 0
        lives = 1
        spaceship.pos(400,500)
        a.pos=(random.randint(0,800),0)
        c.pos=(random.randint(0,800),0)
        G=False
pgzrun.go()