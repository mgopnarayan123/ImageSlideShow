from itertools import cycle
from PIL import Image,ImageTk
import time
import tkinter as tk

root=tk.Tk()
root.title("Image Slide Show")

# list of image
images_paths=[
    r"D:\Python Basic\Image\card_1.jpg",
    r"D:\Python Basic\Image\card_2.jpg",
    r"D:\Python Basic\Image\card_3.jpg",
    r"D:\Python Basic\Image\card_4.jpg",
    r"D:\Python Basic\Image\card_5.jpg"
]

# resize the image to 1080 x 1080
image_size=(1080,1080)
images=[Image.open(path).resize(image_size) for path in images_paths]
photo_images=[ImageTk.PhotoImage(img) for img in images]

label=tk.Label(root)
label.pack()

def update_image():
    for pimg in photo_images:
        label.config(image=pimg)
        label.update()
        time.sleep(3)

slideshow=cycle(photo_images)

def start_slideshow():
    for _ in range(len(images_paths)):
        update_image()

play_button=tk.Button(root,text='Play SlideShow',command=start_slideshow)
play_button.pack()

root.mainloop()