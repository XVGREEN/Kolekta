from math import floor
from ultralytics import YOLO
from utils import *
import cv2
from tkinter import filedialog as fd

    
screen_size=Vec(900,720)
# Load a pretrained YOLO model (YOLOv8n is the smallest)


# Path to your test image


#Run inference


# show default image


# calculate box centers and save
def get_points(results,destiny,origin,targets,origin_names,target_names,destiny_name,model):
    for box in results[0].boxes:
        x1, y1, x2, y2 = box.xyxy[0]
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2

        cls=int(box.cls[0])
        cls_name=model.names[cls]
        if cls_name in target_names:
            targets.append(Vec(cx, cy))  
        elif cls_name in origin_names:
            origin.x= cx
            origin.y= cy

        elif cls_name == destiny_name:
            destiny.x= cx
            destiny.y= cy
    
       

def closest_point(p,vects):
    r=vects[0]
    for v in vects:
        if(Vec(v.x-p.x,v.y-p.y).length()<Vec(r.x-p.x,r.y-p.y).length()):
            r=v
    return r


def order_points(origin,destiny,targets):
    ordered=[origin]
    while targets:
        p= ordered[-1]
        closest=closest_point(p,targets)
        ordered.append(closest)
        targets.remove(closest)
    ordered.append(destiny)
    return ordered


def draw_lines (bg_img,img_resized2,points):
    length= len(points)
    color1=(0,150,250)
    color2=(0,100,255)
    for i in range(0,length-1):
        p1=Vec(points[i].x,points[i].y)
        p2=Vec(points[i+1].x,points[i+1].y)
        t= float(i+.01)/(length-1)
        color=(lerp(color1[0],color2[0],t),lerp(color1[1],color2[1],t),lerp(color1[2],color2[2],t))
        cv2.line(bg_img,(int(p1.x),int(p1.y)),(int(p2.x),int(p2.y)),color,2,cv2.LINE_AA)
        cv2.line(img_resized2,(int(p1.x),int(p1.y)),(int(p2.x),int(p2.y)),(100,100,100),2,cv2.LINE_AA)

def draw_circles(img,img_circled,targets):
    for i in range(0,len(targets)):
           color=(100,100,100)
           if(i==0):
               color=(0,150,250)
           if(i==len(targets)-1):
               color=(20,100,250)     
           cv2.circle(img, (int(targets[i].x), int(targets[i].y)), 20,color, -1)
           cv2.circle(img_circled, (int(targets[i].x), int(targets[i].y)), 50,(100,100,100), 2)
    
def show_anim(img_resized, img_resized2, img_circled, bg_resized, img_detected, ordered):
    i = 0
    page = True
    running = True

    while running:
        final_img = img_resized.copy()

        # Phase 1: Detecting
        if i < 50:
            cv2.putText(final_img, f"Detecting targets {int(i)}%", (300, 50),
                        cv2.FONT_HERSHEY_DUPLEX, 1, (0, 200, 0), 1, cv2.LINE_AA)
            scale = int(100 - i)
            for j in range(len(ordered) - 1):
                p = ordered[j]
                cv2.circle(final_img, (int(p.x), int(p.y)), scale, (100, 100, 100), 2)

        # Phase 2: Computing Route
        elif 50 <= i < 100:
            final_img = img_circled.copy()
            cv2.putText(final_img, f"Computing Route {int(i)}%", (300, 50),
                        cv2.FONT_HERSHEY_DUPLEX, 1, (0, 200, 0), 1, cv2.LINE_AA)
            for j in range(len(ordered) - 1):
                p1, p2 = ordered[j], ordered[j+1]
                t = (i - 50) / 50.0
                c = Vec(lerp(p1.x, p2.x, t), lerp(p1.y, p2.y, t))
                cv2.line(final_img, (int(p1.x), int(p1.y)), (int(c.x), int(c.y)), (100, 100, 100), 2, cv2.LINE_AA)

        # Phase 3: Transition
        elif 100 <= i < 160:
            final_img = img_detected.copy()

        # Phase 4+: Interaction
        else:
            key = cv2.waitKey(5) & 0xff
            if key == ord("v"):
                page = not page
            elif key == ord("q"):
                running = False
            elif key == ord("p"):
                i = 160

            final_img = img_detected.copy() if page else bg_resized.copy()

        
        if 160 < i < 460 and not page:
            progress = ((i - 160.) / 300.) * (len(ordered) - 1)
            segment = int(progress)
            segment = min(segment, len(ordered) - 2)   
            t = progress - segment                     

            p1, p2 = ordered[segment], ordered[segment + 1]
            x = lerp(p1.x, p2.x, t)
            y = lerp(p1.y, p2.y, t)

            cv2.circle(final_img, (int(x), int(y)), 20, (100, 150, 200), -1)



        cv2.imshow("Route View", final_img)
        
        i += 1
        if(i>460.):
            i=160.
        if cv2.waitKey(16) & 0xff == ord("q"):
            cv2.destroyAllWindows()
            break
