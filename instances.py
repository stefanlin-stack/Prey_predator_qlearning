import pygame
import random
from ENV import *
import math

class Base:
    def __init__(self,r,c,color,width,height):
        self.r=r
        self.c=c

        self.width=width
        self.height=height

        self.color=color

        self.update_rect()

    def update_rect(self):

        self.x=int(self.r*self.width)
        self.y=int(self.c*self.height)

        self.rect=pygame.Rect(self.x,self.y,self.width,self.height)

    def render(self,window):

        self.update_rect()
        pygame.draw.rect(window,self.color,self.rect)


class Prey(Base):

    def __init__(self,r,c,color,width,height):

        super().__init__(r,c,color,width,height)

        self.directions=['left','right','up','down']
        self.vector_direct=[[-1,0],[1,0],[0,-1],[0,1]]

        self.lrate=0.1
        self.exploration=1
        self.discount=0.9

        self.qtable={}
    
    def move(self,predator):

        '''
        wall_dr is greater than ROWS/2 than its left and if its less its RIGHT wall
        wall_dc is greater than COLUMNS/2 than its up and if its less its down wall
        
        '''

        self.predator=predator
        self.Q()



    def Q(self):

        '''
        dr=predator.r-self.r
        dc=predator.c-self.c

        predator.r+pred_dr=self.r
        preadator.c+pred_dc=self.c

        new_dr=dr-movement_r
        new_dc=dc.movement_c

        prey.r=predator.r-new_dr
        prey.c=predator-new_dc

        score=oldscore+learning rate*(reard+self.discount*future score-old score)        
        '''
        oldstate=self.caculate_differences()
        self.add(oldstate)

        epilson=random.random()

        if epilson<=self.exploration:

            direction,vector=self.random_move()

            new_pred_dr=oldstate[0]-vector[0]
            new_pred_dc=oldstate[1]-vector[1]


            self.r=self.predator.r-new_pred_dr
            self.c=self.predator.c-new_pred_dc

            self.wrapping()

            oldscore=self.qtable[oldstate][direction]

            new_pred_dr,new_pred_dc=self.caculate_differences()

            newstate=(new_pred_dr,new_pred_dc)

            self.calc(oldstate,newstate,direction,oldscore)
        else:
            scores=self.get_scores(oldstate)
            bestmove=max(scores)
            for i in range(len(scores)):
                if scores[i]==bestmove:
                    vector=self.vector_direct[i]
                    direction=self.directions[i]

            
            new_pred_dr=oldstate[0]-vector[0]
            new_pred_dc=oldstate[1]-vector[1]


            self.r=self.predator.r-new_pred_dr
            self.c=self.predator.c-new_pred_dc

            self.wrapping()

            new_pred_dr,new_pred_dc=self.caculate_differences()

            newstate=(new_pred_dr,new_pred_dc)
            oldscore=bestmove

            self.calc(oldstate,newstate,direction,oldscore)

    def wrapping(self):
        if self.r>ROWS-1:
            self.r=0
        elif self.r<0:
            self.r=ROWS-1

        if self.c>COLUMNS-1:
            self.c=0

        elif self.c<0:
            self.c=COLUMNS-1

    def calc(self,oldstate,newstate,direction,oldscore):

        reward=self.get_reward(oldstate,newstate)

        self.add(newstate)

        future_score=max(self.get_scores(newstate))

        score=oldscore+self.lrate*(reward+self.discount*future_score-oldscore)
        self.qtable[oldstate][direction]=score



    def get_scores(self,state):
        scores=[]
        for d in self.directions:
            scores.append(self.qtable[state][d])

        return scores

    def get_reward(self,oldstate,newstate):

        old_pred_dist=math.sqrt(oldstate[0]**2+oldstate[1]**2)


        new_pred_dist=math.sqrt(newstate[0]**2+newstate[1]**2)


        if new_pred_dist==0:
            return -100

        pred_change=new_pred_dist-old_pred_dist


        return pred_change
    
    def add(self,state):

        if state not in self.qtable: self.qtable.update({state:{"left":0,"right":0,'up':0,'down':0}})

    def caculate_differences(self):
        pred_dr=self.predator.r-self.r
        pred_dc=self.predator.c-self.c


        return (pred_dr,pred_dc)

        

    def random_move(self):
        index=random.randint(0,len(self.directions)-1)

        return self.directions[index],self.vector_direct[index]
        


class Predator(Base):
    def move(self,prey):
        dr=self.r-prey.r
        dc=self.c-prey.c

        if dr==0:
            dr=0
        else:
            dr/=abs(dr)

        if dc==0:
            dc=0
        else:
            dc/=abs(dc)

        self.r-=dr
        self.c-=dc

        if self.r<0:
            self.r=ROWS-1

        elif self.r>ROWS-1:
            self.r=0

        if self.c<0:
            self.c=COLUMNS-1
        elif self.c>COLUMNS-1:
            self.c=0