from ursina import *

app = Ursina()
window.title = "Ursina - Python 3.12 portable"

cube = Entity(
    model="cube",
    color=color.azure,
    scale=2,
    rotation=(20, 30, 0),
)

ground = Entity(
    model="plane",
    color=color.dark_gray,
    scale=10,
    y=-1.1,
    collider="box",
)

def update():
    cube.rotation_y += 30 * time.dt

app.run()
