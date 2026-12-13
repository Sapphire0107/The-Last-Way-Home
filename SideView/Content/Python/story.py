from math import sin

class Story:
    def __init__(self):
        self.x,self.face,self.stage,self.time=118,1,0,0
        self.enemy,self.light,self.charge,self.boy=865,False,0,1650
        self.old=set()
        self.walk=0
        self.message=""
    def step(self,dt,keys):
        press=keys-self.old
        self.old=keys
        if "R" in press:self.__init__()
        self.time+=dt
        s=self.stage
        if "F" in press:self.light=not self.light
        direction=int("D" in keys)-int("A" in keys)
        self.bob=0
        if s in (0,2,3,4,7) and direction:
            self.face=direction
            self.walk+=dt*12
            self.bob=abs(sin(self.walk))*3
            cap={0:401,2:690,3:self.enemy-20,4:1430,7:2000}[s]
            self.x=max(75,min(cap,self.x+direction*dt*125))
        if s==0:
            close=abs(self.x-355)<60
            self.message="E    /    Answer the phone" if close else "A  D    /    Walk to the ringing phone   >"
            if close and "E" in press:self.go(1)
        elif s==1:
            self.message="Officer Zhou.  It's been a long time." if self.time<3 else "Do you remember the White Crow case?"
            if self.time>6:self.light=False;self.go(2)
        elif s==2:
            self.message="F    /    Switch on the flashlight" if not self.light else "Footsteps in the records room   >"
            if self.x>560 and self.light:self.go(3)
        elif s==3:
            gap=self.enemy-self.x
            focus=self.face==1 and self.light and "SpaceBar" in keys and gap<310
            self.enemy-=dt*(18 if focus else 62)
            self.charge=max(0,self.charge+dt*(1 if focus else -.4))
            self.message="Face right   /   F  Light   +   Hold SPACE   %d%%"%min(100,self.charge*50)
            if self.charge>=2:self.go(4)
            elif gap<37:self.go(9)
        elif s==9:
            self.message="You cannot leave, Officer Zhou."
            if self.time>2:
                self.enemy,self.x,self.charge,self.face,self.light=865,565,0,1,True
                self.go(3)
        elif s==4:
            close=abs(self.x-1370)<65
            self.message="E    /    Pick up the photograph" if close else "Something glints on the floor   >"
            if close and "E" in press:self.go(5)
        elif s==5:
            self.message="Xiaoyu, age nine.   /   E   Turn photo over"
            if "E" in press:self.go(6)
        elif s==6:
            self.message="Dad, will you come home today?   /   E"
            if "E" in press:self.go(7)
        elif s==7:
            self.message="Xiaoyu?    /    Follow the yellow coat   >"
            if self.x>1470:self.boy=min(2050,self.boy+dt*152)
            if self.x>1900:self.go(8)
        else:self.message="MIST     /     End of Chapter 01     /     R   Replay"
    def go(self,n):
        self.stage=n
        self.time=0

