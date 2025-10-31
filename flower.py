from turtle import *
import colorsys

speed(0)
bgcolor("Black")
h = 0

# Main loop to draw the flower pattern
for i in range(16):
    for j in range(18):
        c = colorsys.hsv_to_rgb(h, 1, 1)  # Get color from HSV
        color(c)  # Set the color
        h += 0.005  # Increment the color hue
        rt(90)  # Turn right by 90 degrees
        circle(150 - j * 6, 90)  # Draw a circle with varying radius
        lt(90)  # Turn left by 90 degrees
        circle(150 - j * 6, 90)  # Draw another circle
        rt(180)  # Turn right by 180 degrees
        circle(40, 24)  # Small circle for effect

# End the turtle graphics after the drawing is complete
done()
