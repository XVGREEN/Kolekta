from math import sqrt
from ultralytics import YOLO
import cv2
from tkinter import filedialog as fd
import imutils
origin_name="kite"
destiny_name="airplane"
targets="banana"

def lerp(a,b,t):
    return a+(b-a)*t
class Vec:
   def __init__ (self,x,y): 
        self.x=x
        self.y=y
   def length(self):
       return sqrt(self.x*self.x+self.y*self.y)

screen_size=Vec(900,720)

# Load a pretrained YOLO model (YOLOv8n is the smallest)
model = YOLO("yolov8n.pt")

# Path to your test image
img = cv2.imread(R"D:\OFICINA\Kolekta\assets\bananas_car_plane.png")
bg_img=cv2.imread(R"D:\OFICINA\Kolekta\assets\bg.png")
img_resized = cv2.resize(img, (screen_size.x,screen_size.y))
bg_resized=cv2.resize(bg_img,(screen_size.x,screen_size.y))  

goals=[]
origin=Vec(400,100)
destiny=Vec(1000,1000)

#Run inference
results = model(img_resized)

# show default image
i=0
while i<1000:
    cv2.imshow("KOLEKTA",img_resized)
    i+=1
    cv2.waitKey(16)


# calculate box centers and save
for box in results[0].boxes:
    x1, y1, x2, y2 = box.xyxy[0]

    w = x2 - x1
    h = y2 - y1

    cx = x1 + w / 2
    cy = y1 + h / 2

    cls=int(box.cls[0])
    cls_name=model.names[cls]

    print(cls_name)
    if cls_name in targets:
        cv2.rectangle(bg_resized, (int(x1), int(y1)), (int(x2), int(y2)), (200,100,100), 2)
        goals.append(Vec(cx, cy))  

    elif(cls_name==origin_name):
        cv2.rectangle(bg_resized, (int(x1), int(y1)), (int(x2), int(y2)), (100,100,200), 2)
        origin.x= cx
        origin.y= cy

    elif(cls_name==destiny_name):
        cv2.rectangle(bg_resized, (int(x1), int(y1)), (int(x2), int(y2)), (50,50,50), 2)
        destiny.x= cx
        destiny.y= cy
   
    

def closest_point(p,vects):
    r=vects[0]
    for v in vects:
        if(Vec(v.x-p.x,v.y-p.y).length()<Vec(r.x-p.x,r.y-p.y).length()):
            r=v
    return r


ordered=[]
ordered.append(origin)
while goals:
    p= ordered[-1]
    closest=closest_point(p,goals)
    ordered.append(closest)
    goals.remove(closest)

ordered.append(destiny)

for i in range(0,len(ordered)-1):
    p1=Vec(ordered[i].x,ordered[i].y)
    p2=Vec(ordered[i+1].x,ordered[i+1].y)
    cv2.line(bg_resized,(int(p1.x),int(p1.y)),(int(p2.x),int(p2.y)),(200,50,50),2,1)





#play animz
for i in range(0,len(ordered)-1):
    t=0.0
    while t<1.0:
        copy=bg_resized.copy()
        a= ordered[i]
        b=ordered[i+1]
        p= Vec(lerp(a.x,b.x,t),lerp(a.y,b.y,t))
        cv2.circle(copy,(int(p.x),int(p.y)),10,(0,0,200),2,-1)
        cv2.imshow("Test",copy)
        t+=1./60.
        cv2.waitKey(16)

cv2.waitKey(1000)







