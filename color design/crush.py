
import turtle as t
from PIL import Image
import time

# 1. Load photograph
img = Image.open("crush.jpg").convert("RGB")

# 2. Resize photograph
width = 120
height = int(img.height * width / img.width)
img = img.resize((width, height))

# 3. Setup drawing screen
screen = t.Screen()
screen.bgcolor("black")
screen.setup(800, 800)
screen.title("Painting Your Portrait ❤️")

t.colormode(255)
t.speed(0)
t.shape("circle")
t.shapesize(0.5)
t.penup()
t.showturtle()

# 4. Manual screen refreshing
screen.tracer(0)

pixel_size = 5

# 5. Start painting
for y in range(height):

    for x in range(width):

        color = img.getpixel((x, y))

        # Move marker to pixel position
        t.goto(
            x * pixel_size - width * pixel_size / 2,
            height * pixel_size / 2 - y * pixel_size
        )

        # Make marker match pixel colour
        t.color(color)

        # Paint the pixel
        t.dot(pixel_size, color)

    # Update after every row
    screen.update()

    # Small painting delay
    time.sleep(0.02)

# 6. Finish painting
t.hideturtle()

screen.mainloop()
