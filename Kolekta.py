from math import sqrt
from ultralytics import YOLO
import cv2
import imutils

def lerp(a,b,t):
    return a+(b-a)*t
class Vec :
   def __init__ (self,x,y): 
        self.x=x
        self.y=y
   def length(self):
       return sqrt(self.x*self.x+self.y*self.y)
# Load a pretrained YOLO model (YOLOv8n is the smallest)
model = YOLO("yolov8n.pt")

# Path to your test image
img = cv2.imread(R"D:\OFICINA\Kolekta\bananas_car.jpg")

# Run inference
results = model(img)
goals=[]
origin=Vec(400,100)
destiny=[]


# calculate box centers and save
for box in results[0].boxes:
    x1, y1, x2, y2 = box.xyxy[0]

    w = x2 - x1
    h = y2 - y1

    cx = x1 + w / 2
    cy = y1 + h / 2

    cls=int(box.cls[0])
    cv2.rectangle(img, (int(x1), int(y1)), (int(x2), int(y2)), (200,100,100), 2)
    cls_name=model.names[cls]
    goals.append(Vec(cx, cy))
    if(cls_name=="kite"):
        print("we have a car")
        cv2.rectangle(img, (int(x1), int(y1)), (int(x2), int(y2)), (100,100,200), 2)
        origin.x= cx
        origin.y= cy
        goals.pop()
   
    

def closest_point(p,vects):
    r=vects[0]
    for v in vects:
        if(Vec(v.x-p.x,v.y-p.y).length()<Vec(r.x-p.x,r.y-p.y).length()):
            r=v
    return r


orderd=[]
orderd.append(origin)
while goals:
    p= orderd[-1]
    closest=closest_point(p,goals)
    orderd.append(closest)
    goals.remove(closest)



for i in range(0,len(orderd)-1):
    p1=Vec(orderd[i].x,orderd[i].y)
    p2=Vec(orderd[i+1].x,orderd[i+1].y)
    cv2.line(img,(int(p1.x),int(p1.y)),(int(p2.x),int(p2.y)),(200,50,50),2,1)





#play animz
for i in range(0,len(orderd)-1):
    t=0.0
    while t<1.0:
        img_copy=img.copy()
        a= orderd[i]
        b=orderd[i+1]
        p= Vec(lerp(a.x,b.x,t),lerp(a.y,b.y,t))
        cv2.circle(img_copy,(int(p.x),int(p.y)),10,(0,0,200),2,-1)
        cv2.imshow("Test",img_copy)
        t+=1./60.
        cv2.waitKey(16)

cv2.waitKey(1000)







