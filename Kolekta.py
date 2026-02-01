from math import sqrt
from sympy import Point
from ultralytics import YOLO
import cv2

class Vec :
   def __init__ (self,x,y): 
        self.x=x
        self.y=y
   def length(self):
       return sqrt(self.x*self.x+self.y*self.y)

# Load a pretrained YOLO model (YOLOv8n is the smallest)
model = YOLO("yolov8n.pt")

# Path to your test image
img = cv2.imread("bus.jpg")

# Run inference
results = model(img)
goals=[]
orderer_goals=[]
origin=Vec(100,400)


# calculate box centers and save
for box in results[0].boxes:
    x1, y1, x2, y2 = box.xyxy[0]

    w = x2 - x1
    h = y2 - y1

    cx = x1 + w / 2
    cy = y1 + h / 2
    # draw box correctly
    cv2.rectangle(img, (int(x1), int(y1)), (int(x2), int(y2)), (100,100,200), 2)
   # cv2.line(img,   (int(origin.x), int(origin.y)),(int(cx), int(cy)),(100,0,0),3,1)
    goals.append(Vec(cx, cy))

goals=sorted(goals,key=lambda p: p.length())

for i in range(0,len(goals)-1):
    p1=Vec(goals[i].x,goals[i].y)
    p2=Vec(goals[i+1].x,goals[i+1].y)
    cv2.line(img,(int(p1.x),int(p1.y)),(int(p2.x),int(p2.y)),(200,50,50),2,1)







cv2.imshow("Test",img)
cv2.waitKey(20000)






