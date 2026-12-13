import math,json,os
with open(os.path.join(os.path.dirname(__file__),"../../layout.json")) as file:
    walls=json.load(file)["walls"]
class Story:
    def __init__(self):
        self.x,self.y=202,274
        self.stage=self.time=self.charge=self.walk=0
        self.cx,self.cy=1100,295
        self.bx=1600
        self.face,self.dx,self.dy=1,1,0
        self.light=False
        self.old=set()
        self.message=""
    def go(self,n):
        self.stage=n
        self.time=0
    def clear(self,x,y):
        cap=684 if self.stage<2 else 1406 if self.stage<7 else 2120
        return 36<x<cap and 23<y<542 and not any(a-16<x<a+w+16 and b-13<y<b+d+13 for a,b,w,d in walls)
    def step(self,dt,k):
        press=k-self.old
        if "R" in press:self.__init__()
        self.old=k
        self.time+=dt
        s=self.stage
        if "F" in press:self.light=not self.light
        a=("D" in k)-("A" in k)
        b=("S" in k)-("W" in k)
        dist=math.hypot(a,b)
        self.bob=0
        if dist and s in (0,2,3,4,7):
            self.dx,self.dy=a/dist,b/dist
            if a:self.face=a
            x=self.x+dt*152*self.dx
            y=self.y+dt*152*self.dy
            if self.clear(x,self.y):self.x=x
            if self.clear(self.x,y):self.y=y
            self.walk+=dt*12
            self.bob=3*abs(math.sin(self.walk))
        if s==0:
            near=math.hypot(self.x-370,self.y-151)<106
            self.message="E   /   Answer" if near else "W A S D   /   Find the phone on the front desk"
            if near and "E" in press:self.go(1)
        elif s==1:
            self.message="Officer Zhou. It's been a long time." if self.time<2.6 else "Do you remember the White Crow case?"
            if self.time>5.4:self.light=False;self.go(2)
        elif s==2:
            self.message="F   /   Flashlight" if not self.light else "Cross the lower doorway on the right"
            if self.x>753 and self.light:self.go(3)
        elif s==3:
            dx,dy=self.cx-self.x,self.cy-self.y
            gap=max(.1,math.hypot(dx,dy))
            focus=self.light and "SpaceBar" in k and gap<420
            if focus:
                self.dx,self.dy=dx/gap,dy/gap
                self.face=1 if dx>0 else -1
            speed=14 if focus else 63
            self.cx-=speed*dt*dx/gap
            self.cy-=speed*dt*dy/gap
            self.charge=max(0,self.charge+dt*(1 if focus else -.4))
            self.message="F   Light    /   Hold SPACE to focus   %d%%"%min(100,self.charge*50)
            if gap<33:self.go(9)
            elif self.charge>=2:self.go(4)
        elif s==9:
            self.message="You cannot leave, Officer Zhou."
            if self.time>2:
                self.x,self.y,self.cx,self.cy,self.light,self.charge=775,375,1100,295,True,0
                self.go(3)
        elif s==4:
            near=math.hypot(self.x-1228,self.y-138)<86
            self.message="E   /   Inspect the photograph" if near else "Find the photograph under the far window"
            if near and "E" in press:self.go(5)
        elif s in (5,6):
            self.message="Xiaoyu, age nine.    E   /   Turn over" if s==5 else "Dad, will you come home today?    E"
            if "E" in press:self.go(s+1)
        elif s==7:
            self.message="Follow the yellow coat through the upper doorway"
            if self.x>1400:self.bx=min(2075,self.bx+155*dt)
            if self.x>1960 and self.y<265:self.go(8)
        else:self.message="MIST    /    End of Chapter 01    /    R   Replay"
