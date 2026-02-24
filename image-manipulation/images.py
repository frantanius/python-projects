from PIL import Image, ImageFilter

# ----------------------
# -------Filter---------
# ----------------------
# SHARPEN
with Image.open('./images/pikachu.jpg') as im:
    out = im.filter(ImageFilter.SHARPEN)
    out.save('./results/pikachu-sharpen.png', 'png')
# BlUR
with Image.open('./images/pikachu.jpg') as im:
    out = im.filter(ImageFilter.BLUR)
    out.save('./results/pikachu-blur.png', 'png')

# ----------------------
# -----Converting-------
# ----------------------
# GREY
with Image.open('./images/pikachu.jpg') as im:
    out = im.convert('L')
    out.save('./results/pikachu-grey.png', 'png')
# RESIZE
with Image.open('./images/pikachu.jpg') as im:
    out = im.convert('L')
    resize = out.resize((300, 300))
    resize.save('./results/pikachu-resize.png', 'png')
# ROTATE
with Image.open('./images/pikachu.jpg') as im:
    out = im.convert('L')
    rotate = out.rotate(90)
    rotate.save('./results/pikachu-rotate.png', 'png')
# CROP
with Image.open('./images/pikachu.jpg') as im:
    out = im.convert('L')
    box = (100, 100, 400, 400)
    crop = out.crop(box)
    crop.save('./results/pikachu-crop.png', 'png')
# THUMBNAIL
with Image.open('./images/astro.jpg') as im:
    im.thumbnail((400, 200))  # original size was (5611, 5339)
    im.save('./results/thumbnail.jpg')
