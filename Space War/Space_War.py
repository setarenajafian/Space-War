import winsound
import random
import time
import sys

#import the turtle module 
import turtle
turtle.forward(0)
turtle.speed(0)
turtle.bgcolor("black")
turtle.bgpic("assets/images/spacebg.gif")
turtle.hideturtle()
turtle.title("Space War")
turtle.setundobuffer(1)
turtle.tracer(0)

class Sprite(turtle.Turtle):
    def __init__(self, shape, color, startx, starty):
        turtle.Turtle.__init__(self, shape)
        self.speed(0)
        self.penup()
        self.color(color)
        self.forward(0)
        self.goto(startx, starty)
        self.speed = 1

    def Move(self):
        self.forward(self.speed)

        #boundry detection
        if self.xcor() > 290 :
            self.setx(290)
            self.right(60)

        if self.xcor() < -290 :
            self.setx(-290)
            self.right(60)

        if self.ycor() > 290 :
            self.sety(290)
            self.right(60)

        if self.ycor() < -290 :
            self.sety(-290)
            self.right(60)

    def is_collision(self, other):
        if (self.xcor() >= (other.xcor() -20)) and \
        (self.xcor() <= (other.xcor() +20)) and \
       (self.ycor() >= (other.ycor() -20)) and \
       (self.ycor() <= (other.ycor() +20)):
              return True
        else:
              return False


class Player(Sprite):
    def __init__(self, shape, color, startx, starty):
        Sprite.__init__(self, shape, color, startx, starty)
        self.shapesize(stretch_wid=0.6, stretch_len=1.1, outline=None)
        self.speed = 4
        self.lives = 5

    def turn_left(self):
        self.left(45)

    def turn_right(self):
        self.right(45)

    def accelerate(self):
        self.speed +=1

    def decelerate(self):
        self.speed -=1


class Game():
    def __init__(self):
        self.level = 0
        self.state = "Playing"
        self.lives = 5
        self.score = 0
        self.pen = turtle.Turtle()

    def draw_border(self):
        self.pen.speed(0)
        self.pen.color("white")
        self.pen.pensize(3)
        self.pen.penup()
        self.pen.goto(-300, 300)
        self.pen.pendown()
        for side in range(4):
            self.pen.forward(600)
            self.pen.right(90)
        self.pen.penup()
        self.pen.hideturtle()
        self.pen.pendown()

    def show_status(self):
        self.pen.undo()
        msg = "Score: %s  Lives: %s  Level: %s" % (self.score, self.lives, self.level)
        self.pen.penup()
        self.pen.goto(-300, 310)
        self.pen.write(msg, font=("Arial", 16, "normal"))


class Enemy(Sprite):
    def __init__(self, shape, color, startx, starty):
        Sprite.__init__(self, shape, color, startx, starty)
        self.speed = 6
        self.setheading(random.randint(0,360))


class Particle(Sprite):
    def __init__(self, shape, color, startx, starty):
        Sprite.__init__(self, shape, color, startx, starty)
        self.shapesize(stretch_wid=0.1, stretch_len=0.1, outline=None)
        self.goto(-1000,1000)
        self.frame = 0

    def explode(self,startx, starty):
        self.goto(startx, starty)
        self.setheading(random.randint(0,360))
        self.frame = 1
        
    def Move(self):
        if self.frame > 0:
            self.forward(6)
            self.frame += 1

        if self.frame > 20:
            self.frame = 0
            self.goto(-1000,-1000)


class Ally(Sprite):
    def __init__(self, shape, color, startx, starty):
        Sprite.__init__(self, shape, color, startx, starty)
        self.speed = 6
        self.setheading(random.randint(0,360))

    def Move(self):
        self.forward(self.speed)

        #boundry detection
        if self.xcor() > 290 :
            self.setx(290)
            self.left(60)

        if self.xcor() < -290 :
            self.setx(-290)
            self.left(60)

        if self.ycor() > 290 :
            self.sety(290)
            self.left(60)

        if self.ycor() < -290 :
            self.sety(-290)
            self.left(60)


class Bullet(Sprite):
    def __init__(self, shape, color, startx, starty):
        Sprite.__init__(self, shape, color, startx, starty)
        self.shapesize(stretch_wid=0.2, stretch_len=0.4, outline=None)
        self.speed = 20
        self.status = "ready"
        self.goto(-1000,1000)

    def fire(self):
        if self.status == "ready":
            #play bullet sound
            winsound.PlaySound("assets/sounds/shoot.wav", winsound.SND_ASYNC)
            self.goto(player.xcor(), player.ycor())
            self.setheading(player.heading())
            self.status = "firing"

    def Move(self):

        if self.status == "ready":
            self.goto(-1000,1000)

        if self.status == "firing":
           self.forward(self.speed)

        #border check
        if (self.xcor() > 290 or self.xcor() < -290 or
            self.ycor() > 290 or self.ycor() < -290):
            self.goto(-1000,1000)
            self.status = "ready"


#create game object 
game = Game()

#draw the game border
game.draw_border()

#show game status
game.show_status()

#create sprites
player = Player("triangle", "white", 0, 0)
bullet = Bullet("triangle", "yellow", 0, 0)

Enemies = []
for i in range(6):
    Enemies.append(Enemy("circle", "red", random.randint(-200,200), random.randint(-200,200)))

Allies = []
for i in range(6):
    Allies.append(Ally("square", "blue", random.randint(-200,200), random.randint(-200,200)))

Particles = []
for i in range(20):
    Particles.append(Particle("circle", "orange", 0, 0))

#keyboard binding
turtle.onkey(player.turn_left,"Left")
turtle.onkey(player.turn_right,"Right")
turtle.onkey(player.accelerate,"Up")
turtle.onkey(player.decelerate,"Down")
turtle.onkey(bullet.fire, "space")
turtle.listen()

#main game loop
while True:
    turtle.update()
    time.sleep(0.03)

    player.Move()
    bullet.Move()

    for enemy in Enemies[:]:
        enemy.Move()

        #check for collision between player and enemy
        if player.is_collision(enemy):
           winsound.PlaySound("assets/sounds/explosion.wav", winsound.SND_ASYNC)
           enemy.goto(random.randint(-250,250), random.randint(-250,250))
           game.lives -= 1
           game.show_status()

        #check for collision between bullet and enemy
        if bullet.is_collision(enemy):
           winsound.PlaySound("assets/sounds/explosion.wav", winsound.SND_ASYNC)

           #create explosion particles
           for particle in Particles:
               particle.explode(enemy.xcor(), enemy.ycor())

           enemy.hideturtle()
           Enemies.remove(enemy)

           bullet.status = "ready"
           bullet.goto(-1000, 1000)

           game.score += 10
           game.show_status()

    for ally in Allies:
        ally.Move()

        #check for collision between bullet and ally
        if bullet.is_collision(ally):
           winsound.PlaySound("assets/sounds/explosion.wav", winsound.SND_ASYNC)
           ally.goto(random.randint(-250,250), random.randint(-250,250))
           bullet.status = "ready"
           game.lives -= 1
           game.show_status()

    for particle in Particles:
        particle.Move()

    # WIN
    if len(Enemies) == 0:
        game.level += 1
        ans = turtle.textinput("Win", "Congratulations, you won. Do you want to play again?")
        if ans != "yes":
            sys.exit()
        game.lives = 5
        game.score = 0
        Enemies.clear()
        for i in range(6):
            Enemies.append(Enemy("circle", "red", random.randint(-200,200), random.randint(-200,200)))
        game.show_status()

    # LOSE
    if game.lives <= 0:
        ans = turtle.textinput("Lose", "Sorry, you lost. Do you want to play again?")
        if ans != "yes":
            sys.exit()
        game.level = 0
        game.lives = 5
        game.score = 0
        Enemies.clear()
        for i in range(6):
            Enemies.append(Enemy("circle", "red", random.randint(-200,200), random.randint(-200,200)))
        game.show_status()
