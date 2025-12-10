import colorgram

colors = colorgram.extract('image.jpg', 30
                           )
rgb_colors = []
for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    # add it to a tuple
    new_color = (r, g, b)
    rgb_colors.append(new_color)
    # rgb_colors.append(color.rgb)
    # the format above gives the colours with rgb, separating it makes it usable in python
    # copy the colours to a new file and rename.

print(rgb_colors)
