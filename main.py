import random
import pgzrun

WIDTH=500
HEIGHT=500
TITLE="PAQUETA CRISPS"
list=[]
for i in range(8):
    satelitte=Actor("satelitte")
    satelitte.pos=random.randint(0,400), random.randint(0,400)
    list.append(satelitte)
score=0
msg=""

def draw():

    screen.clear()
    screen.blit("stars",(0,0))
    for satelitte in list:
        satelitte.draw()
        screen.draw.text(str( list.index(satelitte)+1),(satelitte.x,satelitte.y+20))
def on_mouse_down(pos):
    pass 

def update():
    pass












pgzrun.go()


