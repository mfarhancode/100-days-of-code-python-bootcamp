
import tkinter as tk
from tkinter import Label, filedialog, Button, Entry, OptionMenu, StringVar
from PIL import ImageTk, Image, ImageDraw, ImageFont

root = tk.Tk()
root.title('Watermarker')
root.minsize(width=500, height=500)
root.config(padx=30, pady=20)

img = None

# upload image
def open_file_name():
    filename = filedialog.askopenfilename(
        title='Select an image',
        filetypes=[('Image files', '*.png *.jpg *.jpeg')]
    )
    return filename


def open_img():
    global img

    file = open_file_name()

    if file:
        img = Image.open(file).convert('RGBA')
        show_img(img)


# show image
def show_img(image):
    preview = image.copy()
    preview.thumbnail((400, 300))

    photo = ImageTk.PhotoImage(preview)

    panel.config(image=photo)
    panel.image = photo


# add watermark
def add_watermark():
    global img

    if img is None:
        return

    text = watermark_entry.get()

    if not text:
        return

    watermark = img.copy()

    # create transparent layer
    layer = Image.new('RGBA', watermark.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(layer)

    # watermark font
    font_size = max(20, watermark.width // 25)

    try:
        font = ImageFont.truetype('arial.ttf', font_size)
    except:
        font = ImageFont.load_default()

    # watermark position
    position = position_var.get()

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    if position == 'Bottom Right':
        x = watermark.width - text_width - 20
        y = watermark.height - text_height - 20
    elif position == 'Bottom Left':
        x = 20
        y = watermark.height - text_height - 20
    elif position == 'Top Right':
        x = watermark.width - text_width - 20
        y = 20
    else:
        x = 20
        y = 20

    # draw watermark
    draw.text(
        (x, y),
        text,
        font=font,
        fill=(255, 255, 255, 150)
    )

    # combine images
    watermark = Image.alpha_composite(watermark, layer)

    show_img(watermark)

    # save result for later
    global final_img
    final_img = watermark


# save image
def save_img():
    if final_img is None:
        return

    filename = filedialog.asksaveasfilename(
        defaultextension='.png',
        filetypes=[('PNG Image', '*.png'), ('JPEG Image', '*.jpg')]
    )

    if filename:
        final_img.convert('RGB').save(filename)


final_img = None

# upload button
btn = Button(root, text='Open Image', command=open_img)
btn.grid(row=0, column=0, pady=10)

# watermark text
Label(root, text='Watermark Text').grid(row=1, column=0, pady=5)

watermark_entry = Entry(root, width=30)
watermark_entry.grid(row=2, column=0, pady=5)

# watermark position
Label(root, text='Position').grid(row=3, column=0, pady=5)

position_var = StringVar()
position_var.set('Bottom Right')

OptionMenu(
    root,
    position_var,
    'Bottom Right',
    'Bottom Left',
    'Top Right',
    'Top Left'
).grid(row=4, column=0, pady=5)

# apply watermark button
Button(
    root,
    text='Add Watermark',
    command=add_watermark
).grid(row=5, column=0, pady=10)

# save button
Button(
    root,
    text='Save Image',
    command=save_img
).grid(row=6, column=0, pady=5)

# image preview
panel = Label(root)
panel.grid(row=7, column=0, pady=15)

root.mainloop()
