from PIL import Image
image = Image.open("monro.jpg")

red, green, blue = image.split()

bias = 50
width, height = image.size

left_red = red.crop((bias, 0, width, height))
middle_red = red.crop((bias/2, 0, width - bias/2, height))
new_red = Image.blend(left_red, middle_red, 0.5)

right_blue = blue.crop((0, 0, width - bias, height))
middle_blue = blue.crop((bias/2, 0, width - bias/2, height))
new_blue = Image.blend(right_blue, middle_blue, 0.5)

new_green = green.crop((bias/2, 0, width - bias/2, height))

new_monro = Image.merge('RGB', (new_red, new_green, new_blue))
new_monro.save('new_monro.jpg')

new_monro.thumbnail((80, 80))
new_monro.save('avatar_monro.jpg')