from math import sqrt
def lerp(a,b,t):
    return a+(b-a)*t

class Vec:
   def __init__ (self,x,y): 
        self.x=x
        self.y=y
   def length(self):
       return sqrt(self.x*self.x+self.y*self.y)
   
