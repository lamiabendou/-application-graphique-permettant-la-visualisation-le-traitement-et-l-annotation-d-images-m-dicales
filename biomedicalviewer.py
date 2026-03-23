
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
import numpy as np
import json

class BiomedicalViewer:

    def __init__(self, root):

        self.root = root
        self.root.title("Biomedical Image Analysis Tool")
        self.root.geometry("900x700")

        self.canvas = tk.Canvas(root, width=700, height=500, bg="black")
        self.canvas.pack()

        self.image = None
        self.tk_image = None
        self.rectangles = []
        self.start_x = None
        self.start_y = None

        frame = tk.Frame(root)
        frame.pack(pady=10)

        tk.Button(frame,text="Open Image",command=self.open_image).grid(row=0,column=0)
        tk.Button(frame,text="Enhance Contrast",command=self.enhance_contrast).grid(row=0,column=1)
        tk.Button(frame,text="Gaussian Blur",command=self.blur).grid(row=0,column=2)
        tk.Button(frame,text="Edge Detection",command=self.edge).grid(row=0,column=3)
        tk.Button(frame,text="Draw ROI",command=self.enable_draw).grid(row=0,column=4)
        tk.Button(frame,text="Save Annotation",command=self.save_annotation).grid(row=0,column=5)

        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw_rect)

    def open_image(self):

        path = filedialog.askopenfilename()

        if path:

            img = cv2.imread(path,0)
            self.image = img
            self.display_image(img)

    def display_image(self,img):

        img_rgb = cv2.cvtColor(img,cv2.COLOR_GRAY2RGB)

        img_pil = Image.fromarray(img_rgb)
        img_pil = img_pil.resize((700,500))

        self.tk_image = ImageTk.PhotoImage(img_pil)

        self.canvas.create_image(0,0,anchor=tk.NW,image=self.tk_image)

    def enhance_contrast(self):

        if self.image is None:
            return

        img = cv2.equalizeHist(self.image)
        self.image = img
        self.display_image(img)

    def blur(self):

        if self.image is None:
            return

        img = cv2.GaussianBlur(self.image,(5,5),0)
        self.image = img
        self.display_image(img)

    def edge(self):

        if self.image is None:
            return

        img = cv2.Canny(self.image,100,200)
        self.display_image(img)

    def enable_draw(self):

        self.rectangles = []

    def start_draw(self,event):

        self.start_x = event.x
        self.start_y = event.y

    def draw_rect(self,event):

        self.canvas.delete("rect")

        rect = self.canvas.create_rectangle(
            self.start_x,
            self.start_y,
            event.x,
            event.y,
            outline="red",
            width=2,
            tags="rect"
        )

        self.rectangles.append((self.start_x,self.start_y,event.x,event.y))

    def save_annotation(self):

        data = {"annotations": self.rectangles}

        with open("annotation.json","w") as f:
            json.dump(data,f)

        print("Annotation saved")

root = tk.Tk()
app = BiomedicalViewer(root)
root.mainloop()