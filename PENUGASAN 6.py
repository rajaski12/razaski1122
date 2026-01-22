import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
turtle.bgcolor("white")

# fungsi lingkaran
def lingkaran(radius, warna):
    t.begin_fill()
    t.color(warna)
    t.circle(radius)
    t.end_fill()

# lingkaran luar hitam
t.penup()
t.goto(0, -200)
t.pendown()
lingkaran(200, "black")

# lingkaran putih
t.penup()
t.goto(0, -180)
t.pendown()
lingkaran(180, "white")

# lingkaran biru tengah
t.penup()
t.goto(0, -140)
t.pendown()
lingkaran(140, "navy")

# gambar tangan (sederhana)
t.penup()
t.goto(-40, -20)
t.pendown()
t.color("red")
t.begin_fill()

# telapak
t.forward(80)
t.left(90)
t.forward(100)
t.left(90)
t.forward(80)
t.left(90)
t.forward(100)

t.end_fill()

# jari telunjuk
t.penup()
t.goto(-10, 80)
t.pendown()
t.begin_fill()
t.forward(20)
t.left(90)
t.forward(80)
t.left(90)
t.forward(20)
t.left(90)
t.forward(80)
t.end_fill()

# lingkaran putih di ujung jari
t.penup()
t.goto(0, 170)
t.pendown()
t.begin_fill()
t.color("white")
t.circle(12)
t.end_fill()

turtle.done()