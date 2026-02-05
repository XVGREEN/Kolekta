import os
import tkinter as tk
from tkinter import filedialog
from kolekta import *

def abrir_imagem():
    caminho = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")]
    )
    if caminho:
        entry_image.delete(0, tk.END)
        entry_image.insert(0, caminho)

def calcular_rota():
    origin_name = entry_origin.get()
    target_names = entry_target.get()
    destiny_name= entry_destination.get()
    image_path = entry_image.get()
    image_name = os.path.basename(image_path)
    
    img=cv2.imread(image_path)
    bg_img=cv2.imread(R"D:\OFICINA\Kolekta\assets\bg.png")
    img_resized = cv2.resize(bg_img,(screen_size.x,screen_size.y)) 
    bg_resized=cv2.resize(bg_img,(screen_size.x,screen_size.y))  
    
    origin=Vec(400,100)
    destiny=Vec(1000,1000)
    targets=[]


    results = model(img_resized)
    get_points(results,destiny,origin,target_names,targets,bg_resized)
    cv2.imshow("OUTPUT",bg_resized)
    


    print("Origin:", origin_name)
    print("Target:", target_names)
    print("Destination:", destiny_name)
    print("Image path:", image_path)
    print("Image name:", image_name)
    print("Calculating route...")

root = tk.Tk()
root.title("Route Calculator")
root.geometry("550x240")

# Text fields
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

# Buttons
tk.Button(root, text="Open Image", command=abrir_imagem)\
    .grid(row=4, column=1, pady=10, sticky="w")

tk.Button(root, text="Calculate Route", command=calcular_rota)\
    .grid(row=4, column=1, pady=10, sticky="e")

root.mainloop()
