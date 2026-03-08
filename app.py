from tkinter import Tk, Label, Button, Scale, HORIZONTAL
from tkinter import filedialog
from PIL import Image, ImageTk, ImageFilter, ImageEnhance

# Window create
window = Tk()
window.title("Photo Filter App")
window.geometry("900x700")

current_image = None

# Load Image
def load_image():
    global current_image
    
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files","*.png;*.jpg;*.jpeg")]
    )
    
    if file_path:
        img = Image.open(file_path)
        current_image = img
        display_image(img)

# Display Image
def display_image(img):
    global current_image
    
    resized = img.resize((450,450))
    
    tk_img = ImageTk.PhotoImage(resized)
    
    image_label.config(image=tk_img)
    image_label.image = tk_img

# Apply Filters
def apply_filter(filter_name):
    global current_image
    
    if current_image is None:
        return
    
    if filter_name == "grayscale":
        img = current_image.convert("L")
        
    elif filter_name == "blur":
        img = current_image.filter(ImageFilter.BLUR)
        
    elif filter_name == "sharpen":
        img = current_image.filter(ImageFilter.SHARPEN)
        
    elif filter_name == "edge":
        img = current_image.filter(ImageFilter.FIND_EDGES)
    
    current_image = img
    display_image(img)

# Brightness Slider
def adjust_brightness(value):
    global current_image
    
    if current_image:
        enhancer = ImageEnhance.Brightness(current_image)
        img = enhancer.enhance(float(value))
        display_image(img)

# Save Image
def save_image():
    global current_image
    
    if current_image:
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG file",".png"),("JPG file",".jpg")]
        )
        
        if path:
            current_image.save(path)

# Buttons

Button(window,text="Load Image",command=load_image).pack(pady=10)

image_label = Label(window)
image_label.pack()

Button(window,text="Grayscale",
        command=lambda:apply_filter("grayscale")).pack(pady=5)

Button(window,text="Blur",
        command=lambda:apply_filter("blur")).pack(pady=5)

Button(window,text="Sharpen",
        command=lambda:apply_filter("sharpen")).pack(pady=5)

Button(window,text="Edge Detect",
        command=lambda:apply_filter("edge")).pack(pady=5)

Label(window,text="Brightness").pack()

brightness_slider = Scale(window,
                            from_=0.5,
                            to=2,
                            resolution=0.1,
                            orient=HORIZONTAL,
                            command=adjust_brightness)

brightness_slider.set(1)
brightness_slider.pack()

Button(window,text="Save Image",
        command=save_image).pack(pady=20)

window.mainloop()