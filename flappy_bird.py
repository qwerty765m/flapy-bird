import pygame
import random
import os

pygame.init()

WIDTH, HEIGHT = 500, 700
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 35)
big_font = pygame.font.SysFont("Arial", 60)

BLUE = (120, 200, 255)
GREEN = (0, 200, 0)
DARKGREEN = (0, 170, 0)
WHITE = (255,255,255)
BLACK = (0,0,0)
YELLOW = (255,220,0)

GROUND = HEIGHT - 100

score = 0
highscore = 0

if os.path.exists("highscore.txt"):
    with open("highscore.txt","r") as f:
        highscore = int(f.read())

class Bird:

    def __init__(self):
        self.x = 120
        self.y = HEIGHT//2
        self.vel = 0
        self.gravity = 0.6
        self.jump = -10
        self.size = 22

    def update(self):
        self.vel += self.gravity
        self.y += self.vel

    def fly(self):
        self.vel = self.jump

    def draw(self):
        pygame.draw.circle(screen,YELLOW,(int(self.x),int(self.y)),self.size)
        pygame.draw.circle(screen,BLACK,(self.x+8,self.y-5),3)
        pygame.draw.polygon(screen,(255,120,0),[
            (self.x+18,self.y),
            (self.x+30,self.y-4),
            (self.x+30,self.y+4)
        ])

    def rect(self):
        return pygame.Rect(self.x-self.size,self.y-self.size,self.size*2,self.size*2)

bird = Bird()

pipes = []

PIPE_WIDTH = 90
GAP = 180
PIPE_SPEED = 4

def new_pipe():
    h = random.randint(120,420)
    return {
        "x":WIDTH,
        "top":h,
        "bottom":h+GAP,
        "passed":False
    }

for i in range(3):
    p = new_pipe()
    p["x"] = WIDTH + i*220
    pipes.append(p)

game = "menu"

def reset():
    global bird,pipes,score,game
    bird = Bird()
    score = 0
    pipes = []
    for i in range(3):
        p = new_pipe()
        p["x"] = WIDTH+i*220
        pipes.append(p)
    game = "play"

running = True

while running:

    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game=="menu":
                if event.key==pygame.K_SPACE:
                    reset()

            elif game=="play":
                if event.key==pygame.K_SPACE:
                    bird.fly()

            elif game=="over":
                if event.key==pygame.K_r:
                    reset()

    screen.fill(BLUE)

    pygame.draw.rect(screen,(100,220,100),(0,GROUND,WIDTH,100))

    if game=="menu":

        t = big_font.render("Flappy Bird",True,WHITE)
        screen.blit(t,(WIDTH//2-t.get_width()//2,180))

        s = font.render("SPACE - Start",True,WHITE)
        screen.blit(s,(WIDTH//2-s.get_width()//2,320))

        h = font.render(f"Highscore: {highscore}",True,WHITE)
        screen.blit(h,(WIDTH//2-h.get_width()//2,390))

    elif game=="play":

        bird.update()

        if bird.y+bird.size>=GROUND or bird.y-bird.size<=0:
            game="over"

        for pipe in pipes:

            pipe["x"] -= PIPE_SPEED

            top_rect = pygame.Rect(pipe["x"],0,PIPE_WIDTH,pipe["top"])
            bottom_rect = pygame.Rect(pipe["x"],pipe["bottom"],PIPE_WIDTH,GROUND-pipe["bottom"])

            pygame.draw.rect(screen,GREEN,top_rect)
            pygame.draw.rect(screen,DARKGREEN,bottom_rect)

            if bird.rect().colliderect(top_rect) or bird.rect().colliderect(bottom_rect):
                game="over"

            if not pipe["passed"] and pipe["x"]+PIPE_WIDTH<bird.x:
                pipe["passed"]=True
                score+=1

            if pipe["x"]<-PIPE_WIDTH:
                pipes.remove(pipe)
                pipes.append(new_pipe())

        bird.draw()

        txt = font.render(str(score),True,WHITE)
        screen.blit(txt,(20,20))

    elif game=="over":

        if score>highscore:
            highscore=score
            with open("highscore.txt","w") as f:
                f.write(str(highscore))

        for pipe in pipes:

            top_rect = pygame.Rect(pipe["x"],0,PIPE_WIDTH,pipe["top"])
            bottom_rect = pygame.Rect(pipe["x"],pipe["bottom"],PIPE_WIDTH,GROUND-pipe["bottom"])

            pygame.draw.rect(screen,GREEN,top_rect)
            pygame.draw.rect(screen,DARKGREEN,bottom_rect)

        bird.draw()

        over = big_font.render("GAME OVER",True,WHITE)
        screen.blit(over,(WIDTH//2-over.get_width()//2,180))

        sc = font.render(f"Score: {score}",True,WHITE)
        screen.blit(sc,(WIDTH//2-sc.get_width()//2,290))

        hs = font.render(f"Highscore: {highscore}",True,WHITE)
        screen.blit(hs,(WIDTH//2-hs.get_width()//2,340))

        rs = font.render("Press R to Restart",True,WHITE)
        screen.blit(rs,(WIDTH//2-rs.get_width()//2,420))

    pygame.display.flip()

pygame.quit()