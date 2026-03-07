import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk

image_path = "board.jpg"

# store detected bridges
bridge_boxes = []

def run_aoi():

    global bridge_boxes
    bridge_boxes = []

    mode = mode_var.get()

    img = cv2.imread(image_path)
    display = img.copy()

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray,(5,5),0)

    _, thresh = cv2.threshold(blur,120,255,cv2.THRESH_BINARY_INV)

    contours,_ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    whole_scan = 0
    thin_bridge = 0

    for cnt in contours:

        area = cv2.contourArea(cnt)

        if area < 40:
            continue

        x,y,w,h = cv2.boundingRect(cnt)

        whole_scan += 1

        # STRICT thin bridge rule
        if w > 5 and w < 30 and h < 8:

            thin_bridge += 1
            bridge_boxes.append((x,y,w,h))

            if mode == "Thin Bridge Only":
                cv2.rectangle(display,(x,y),(x+w,y+h),(0,0,255),2)

    if mode == "Whole Scan":
        text = f"Whole Scan Defects: {whole_scan}"
    else:
        text = f"Thin Bridges: {thin_bridge}"

    cv2.putText(display,text,(20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,(0,255,0),2)

    cv2.imshow("AOI Result",display)
    cv2.setMouseCallback("AOI Result", zoom_defect)

def zoom_defect(event,x,y,flags,param):

    if event == cv2.EVENT_LBUTTONDOWN:

        for (bx,by,bw,bh) in bridge_boxes:

            if bx < x < bx+bw and by < y < by+bh:

                img = cv2.imread(image_path)

                zoom = img[by-20:by+bh+20, bx-20:bx+bw+20]

                zoom = cv2.resize(zoom,None,fx=3,fy=3)

                cv2.imshow("Zoom View",zoom)


# ---------- GUI ----------

root = tk.Tk()
root.title("AOI After Wave - Version 3")

tk.Label(root,text="Inspection Mode").pack(pady=5)

mode_var = tk.StringVar()

dropdown = ttk.Combobox(root,textvariable=mode_var,state="readonly")
dropdown["values"] = ("Whole Scan","Thin Bridge Only")
dropdown.current(0)
dropdown.pack(pady=5)

run_btn = tk.Button(root,text="Run Inspection",command=run_aoi)
run_btn.pack(pady=10)

root.mainloop()
