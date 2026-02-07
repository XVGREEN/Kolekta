import os
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
from kolekta import *


photo_img = None

def abrir_imagem():
    global photo_img
    caminho = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")]
    )
    if caminho:
        entry_image.delete(0, tk.END)
        entry_image.insert(0, caminho)

        
        img_cv = cv2.imread(caminho)
        img_cv = cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB) 

        img_pil = Image.fromarray(img_cv)

       
        img_pil = img_pil.resize((530, 320))

        
        photo_img = ImageTk.PhotoImage(img_pil)

  
        image_label.config(image=photo_img)

def calcular_rota():
    origin_names = entry_origin.get().split(",")
    target_names = entry_target.get().split(",")
    destiny_name = entry_destination.get()
    image_path = entry_image.get()
    image_name = os.path.basename(image_path)
    
    img = cv2.imread(image_path)
    bg_img = cv2.imread(R"D:\OFICINA\Kolekta\assets\bg.png")
    img_resized = cv2.resize(img, (screen_size.x, screen_size.y)) 
    img_resized2 = img_resized.copy() 
    img_circled = img_resized.copy() 
    bg_resized = cv2.resize(bg_img, (screen_size.x, screen_size.y))  
    
    
    origin = Vec(400,100)
    destiny = Vec(1000,1000)
    targets = []

    model = YOLO("yolov8n.pt")
    results = model(img_resized)
    get_points(results, destiny, origin, targets, origin_names, target_names, destiny_name, model)
    print(len(targets))
    ordered = order_points(origin, destiny, targets)
    draw_circles(bg_resized,img_circled, ordered)
    draw_lines(bg_resized, img_resized2, ordered)
    img_detetcted = img_circled.copy()
    draw_lines(img,img_detetcted,ordered)
    show_anim(img_resized, img_resized2,img_circled, bg_resized,img_detetcted, ordered)


root = tk.Tk()
root.title("Route Calculator")
root.geometry("550x500") 

tk.Label(root, text="origin").grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_origin = tk.Entry(root, width=45)
entry_origin.grid(row=0, column=1)

tk.Label(root, text="taget").grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_target = tk.Entry(root, width=45)
entry_target.grid(row=1, column=1)

tk.Label(root, text="destination").grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_destination = tk.Entry(root, width=45)
entry_destination.grid(row=2, column=1)

tk.Label(root, text="image").grid(row=3, column=0, padx=10, pady=5, sticky="e")
entry_image = tk.Entry(root, width=45)
entry_image.grid(row=3, column=1)


tk.Button(root, text="Open Image", command=abrir_imagem)\
    .grid(row=4, column=1, pady=10, sticky="w")

tk.Button(root, text="Calculate Route", command=calcular_rota)\
    .grid(row=4, column=1, pady=10, sticky="e")

image_label = tk.Label(root)
image_label.grid(row=5, column=0, columnspan=2, pady=10)

root.mainloop()
