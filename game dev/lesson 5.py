import pgzrun

HEIGHT = 600
WIDTH = 500

def draw():
    screen.draw.rect(Rect(300,310,200,100),"green")
    screen.draw.rect(Rect(300,200,200,100),"yellow")
    screen.draw.rect(Rect(300,90,200,100),"red")

pgzrun.go()
draw()