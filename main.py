import pygame
from ENV import *
from instances import *
import pickle
pygame.init()

class Main:
    def __init__(self):

        self.width=WIDTH
        self.height=HEIGHT

        self.window=pygame.display.set_mode((self.width,self.height))
        self.map=self.gen_map(ROWS,COLUMNS)

        self.prey=Prey(0,0,(0,255,0),TILESIZE,TILESIZE)
        self.predator=Predator(1,0,(255,0,0),TILESIZE,TILESIZE)

        self.fps=100000000000000
        self.clock=pygame.time.Clock()

        self.train=False
        self.moves=0
        self.maxdepth=50
        self.episodes=100

    def gen_map(self,rows,columns):
        d=[]

        for r in range(rows):
            l=[]
            for c in range(columns):
                l.append(" ")

            d.append(l)

        return d

    def save(self):
         print(self.prey.qtable)
         with open("qtable.pkl",'wb') as file:
              pickle.dump(self.prey.qtable,file)

    def ate(self):
        if self.prey.r==self.predator.r and self.prey.c==self.predator.c:
            print('dead',random.random())
            prey_r=random.randint(0,ROWS-1)
            prey_c=random.randint(0,COLUMNS-1)
            predator_r=random.randint(0,ROWS-1)
            predator_c=random.randint(0,COLUMNS-1)

            while predator_r==prey_r and prey_c==predator_c:
                    predator_r=random.randint(0,ROWS-1)
                    predator_c=random.randint(0,COLUMNS-1)
            self.prey.r=prey_r
            self.prey.c=prey_c
            self.predator.r=predator_r
            self.predator.c=predator_c 
        '''self.prey.r=4
        self.prey.c=4
        self.predator.r=4
        self.predator.c=5'''

    def all_possible_pred(self):
        if self.train:
            if self.predator.r<ROWS-1:
                self.predator.r+=1
            elif self.predator.r==ROWS-1:
                self.predator.r=0
                self.predator.c+=1

            if self.predator.r==ROWS-1 and self.predator.c==COLUMNS-1:
                self.fps=10
                self.save()
                self.train=False
                self.prey.exploration=0
        

    def all_possible_prey(self):
        if self.train:
            if self.prey.r<ROWS-1:
                        self.prey.r+=1
            elif self.prey.r==ROWS-1:
                        self.prey.r=0
                        self.prey.c+=1

            while self.prey.r==self.predator.r and self.prey.c==self.predator.c:
                    if self.prey.r<ROWS-1:
                        self.prey.r+=1
                    elif self.prey.r==ROWS-1:
                        self.prey.r=0
                        self.prey.c+=1

            if self.prey.r==ROWS-1 and self.prey.c==COLUMNS-1:
                        self.all_possible_pred()
                        self.prey.r=0
                        self.prey.c=0
            

    
    def render(self):

        self.prey.move(self.predator)
        if self.train==False:
            self.predator.move(self.prey)
        else:
            self.moves+=1
            print(self.moves)
            if self.moves>self.maxdepth:
                self.all_possible_prey()
                self.moves=0

        self.prey.render(self.window)
        self.predator.render(self.window)

    def manual_control(self,event):


        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_a:
                self.prey.r-=1
            if event.key==pygame.K_d:
                self.prey.r+=1
            if event.key==pygame.K_s:
                self.prey.c+=1
            if event.key==pygame.K_w:
                self.prey.c-=1

            if event.key==pygame.K_SPACE:
                self.all_possible_prey()

    def main(self):
        run=True

        if self.train==False:
            with open("qtable.pkl",'rb') as f:
                  self.prey.qtable=pickle.load(f)
            self.prey.exploration=0
            self.fps=10
        while run:

            self.window.fill((0,0,0))
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    run=False

                self.manual_control(event)

            
            self.render()

            if self.train==False:
                self.ate()
            #self.all_possible_pred()

            self.clock.tick(self.fps)

            pygame.display.update()


        pygame.quit()

Main().main()