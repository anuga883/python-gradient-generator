from PIL import Image
Width, Height = 1920, 1080
Color_Izquierdo = (255, 102, 195)
Color_Derecho = (255, 222, 89)
imagen = Image.new("RGB", (Width, Height), Color_Izquierdo)
for x in range(Width):
    t = x / (Width - 1)
    r = int (Color_Izquierdo[0] + (Color_Derecho[0] - Color_Izquierdo[0]) * t)
    g = int (Color_Izquierdo[1] + (Color_Derecho[1] - Color_Izquierdo[1]) * t)
    b = int (Color_Izquierdo[2] + (Color_Derecho[2] - Color_Izquierdo[2]) * t)
    color = (r, g, b)
    for y in range(Height):
        imagen.putpixel((x, y), color)

imagen.save("degradado.png")
