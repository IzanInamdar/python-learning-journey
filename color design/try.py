import turtle as t 
import colorsys 
t.bgcolor('black')
t.speed(0)
for i in range(360):
    c = colorsys.hsv_to_rgb(i/360,1,1)
    t.pencolor(c)
    t.forward(i*1.2)
    t.left(65)