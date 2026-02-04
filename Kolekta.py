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
radius=20
# Load a pretrained YOLO model (YOLOv8n is the smallest)
model = YOLO("yolov8n.pt")

# Path to your test image
img = cv2.imread(R"D:\OFICINA\Kolekta\assets\bananas_car_plane.png")
bg_img=cv2.imread(R"D:\OFICINA\Kolekta\assets\bg.png")
img_resized = cv2.resize(img, (screen_size.x,screen_size.y))
bg_resized=cv2.resize(bg_img,(screen_size.x,screen_size.y))  
img_resized2= img_resized.copy()
goals=[]
origin=Vec(400,100)
destiny=Vec(1000,1000)

#Run inference
results = model(img_resized)


# show default image



# calculate box centers and save
for box in results[0].boxes:
    x1, y1, x2, y2 = box.xyxy[0]

    w = x2 - x1
    h = y2 - y1

    cx = x1 + w / 2
    cy = y1 + h / 2

    cls=int(box.cls[0])
    cls_name=model.names[cls]
    s=int(20)
    print(cls_name)
    if cls_name in targets:
        cv2.circle(bg_resized,(int(cx), int(cy)), radius, (220,220,220), -1)
        goals.append(Vec(cx, cy))  

    elif(cls_name==origin_name):
        cv2.circle(bg_resized, (int(cx), int(cy)), radius,(50,50,200), -1)
        origin.x= cx
        origin.y= cy

    elif(cls_name==destiny_name):
        cv2.circle(bg_resized, (int(cx), int(cy)), radius, ( 0,120,200), -1)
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
    cv2.line(bg_resized,(int(p1.x),int(p1.y)),(int(p2.x),int(p2.y)),(200,200,200),2,cv2.LINE_AA)
    cv2.line(img_resized2,(int(p1.x),int(p1.y)),(int(p2.x),int(p2.y)),(100,100,100),2,cv2.LINE_AA)



i=0.
page=1
runnig=True

while runnig:
    final_img=img_resized.copy()
    #computing
    if(i<100.):
        cv2.putText(final_img,"Computing Route "+str(i)+"%" ,(300,50),cv2.FONT_HERSHEY_DUPLEX,1,(0,200,0),1,cv2.LINE_AA)
        for j in range(0,len(ordered)-1):
            p1=Vec(ordered[j].x,ordered[j].y)
            p2=Vec(ordered[j+1].x,ordered[j+1].y)
            c=Vec(lerp(p1.x,p2.x,i/100.),lerp(p1.y,p2.y,i/100.))
            cv2.line(final_img,(int(p1.x),int(p1.y)),(int(c.x),int(c.y)),(100,100,100),2,cv2.LINE_AA)

    #lerp tansition
    if(i>100. and i<150.):
        final_img=img_resized2

    if(i>150.):
        key=cv2.waitKey(1)  & 0xff
       
        if key==ord("q"):
            page=not page
        if key==ord(" "):
            runnig=False 

            
        if page==1:
            final_img=img_resized2
        else:
            final_img = bg_resized        
              
               
                
                        
    #movement
    """  if( i>500.):
        index=int(i/5.*100.)      
        final_img=bg_resized.copy()
        a= ordered[index]
        b=ordered[index+1]
        p= Vec(lerp(a.x,b.x,i/500.),lerp(a.y,b.y,i/500.))
        cv2.circle(final_img,(int(p.x),int(p.y)),10,(0,0,200),2,-1)
    """     
    #end      

    cv2.imshow("Test",final_img)
    cv2.waitKey(16)
    i+=1




