import turtle
import math
import random
import time
import tkinter as tk

# स्क्रीन सेटअप
screen = turtle.Screen()
screen.title("संध्या तुलसी आरती - Interactive Advanced Python")
screen.setup(width=950, height=740)
screen.bgcolor("#0D1B2A")
screen.tracer(0)

# अलग-अलग लेयर्स के लिए टर्टल
bg = turtle.Turtle()       # स्थिर बैकग्राउंड, गमला, पौधा
garland_t = turtle.Turtle() # माला (बदलने योग्य)
anim = turtle.Turtle()     # लाइव एनीमेशन (आरती, घंटी, तारे, फूल, धुआँ)

for t in (bg, garland_t, anim):
    t.hideturtle()
    t.speed(0)

POT_X = -150
BOY_X = 200

# इंटरैक्टिव स्टेट्स
garland_style = 0
bell_swing_energy = 0.25
extra_petals = []


def draw_rect(t, x, y, w, h, fill, border=None):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.pencolor(border if border else fill)
    t.fillcolor(fill)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)
    t.end_fill()


def draw_circle(t, x, y, r, fill, border=None):
    t.penup()
    t.goto(x, y - r)
    t.setheading(0)
    t.pendown()
    t.pencolor(border if border else fill)
    t.fillcolor(fill)
    t.begin_fill()
    t.circle(r)
    t.end_fill()


def draw_evening_background():
    """संध्या का ग्रेडिएंट आकाश, चाँद, मंदिर के खंभे और आंगन"""
    # संध्या आकाश ग्रेडिएंट (गहरे नीले से हल्के बैंगनी/नारंगी तक)
    sky_colors = ["#0B132B", "#1C2541", "#2B2D42", "#4A2C40", "#7D3C4E", "#B55D4C"]
    y_pos = 370
    strip_h = 95
    for col in sky_colors:
        draw_rect(bg, -475, y_pos - strip_h, 950, strip_h, col)
        y_pos -= strip_h

    # अर्धचंद्र (Crescent Moon)
    draw_circle(bg, -340, 240, 38, "#FFF9C4")
    draw_circle(bg, -325, 250, 34, "#1C2541")

    # तुलसी जी के पीछे दिव्य सुनहरी आभा (Aura Glow)
    for r, col in [(145, "#5C3A31"), (115, "#7A492E"), (85, "#9C612B")]:
        draw_circle(bg, POT_X, 95, r, col)

    # दोनों तरफ मंदिर के सजावटी खंभे
    draw_rect(bg, -475, -210, 45, 580, "#5D2E1F", "#3E1F14")
    draw_rect(bg, 430, -210, 45, 580, "#5D2E1F", "#3E1F14")
    draw_rect(bg, -475, 335, 950, 35, "#4E2416", "#2E120A")

    # आंगन का फर्श
    draw_rect(bg, -475, -370, 950, 165, "#3E2723", "#261612")
    draw_rect(bg, -475, -215, 950, 10, "#6D4C41")

    # रंगोली (चमकदार शाम के रंग)
    rx, ry = POT_X, -295
    for r, col in [(62, "#E91E63"), (48, "#FF9800"), (34, "#FFEB3B"), (20, "#00E676")]:
        draw_circle(bg, rx, ry, r, col)
    for ang in range(0, 360, 30):
        rad = math.radians(ang)
        bg.penup()
        bg.goto(rx + 54 * math.cos(rad), ry + 54 * math.sin(rad))
        bg.dot(7, "#FFFFFF")


def draw_tulsi_pot_and_kalash():
    """तुलसी वृंदावन और पास में तांबे का कलश"""
    bg.pensize(2)
    # चबूतरा और गमला
    draw_rect(bg, POT_X - 125, -228, 250, 22, "#6D3208", "#3E1B04")
    draw_rect(bg, POT_X - 108, -206, 216, 26, "#8D4004", "#4E2402")
    draw_rect(bg, POT_X - 88, -180, 176, 148, "#B71C1C", "#4E2402")
    draw_rect(bg, POT_X - 108, -32, 216, 32, "#8D4004", "#4E2402")
    draw_rect(bg, POT_X - 72, -162, 144, 114, "#D84315", "#FFD54F")

    # गमले पर सुनहरा 'ॐ'
    bg.penup()
    bg.goto(POT_X, -122)
    bg.color("#FFD700")
    bg.write("ॐ", align="center", font=("Arial", 36, "bold"))

    # बाईं ओर तांबे का कलश (आम के पत्ते और नारियल के साथ)
    kx, ky = POT_X - 165, -205
    draw_circle(bg, kx, ky + 18, 22, "#B85D19", "#6D3208")  # कलश का पेट
    draw_rect(bg, kx - 12, ky + 34, 24, 14, "#D87A32", "#6D3208")  # गर्दन
    # आम के पत्ते
    for ang in [45, 75, 105, 135]:
        draw_leaf(bg, kx, ky + 48, ang, 16, "#2E7D32")
    # ऊपर नारियल
    draw_circle(bg, kx, ky + 56, 12, "#5D4037", "#3E2723")

    # दाईं ओर अगरबत्ती स्टैंड
    draw_rect(bg, POT_X + 102, -224, 22, 10, "#FFD700", "#8D6E63")
    bg.pensize(3)
    bg.pencolor("#3E2723")
    bg.penup()
    bg.goto(POT_X + 113, -214)
    bg.pendown()
    bg.goto(POT_X + 128, -168)
    bg.dot(5, "#FF3D00")

    # ज़मीन पर दो दीयों के आधार (बाएँ और दाएँ)
    for dx in (POT_X - 65, POT_X + 65):
        bg.penup()
        bg.goto(dx - 24, -242)
        bg.setheading(-90)
        bg.color("#5D2E1F", "#A0522D")
        bg.begin_fill()
        bg.circle(24, 180)
        bg.left(90)
        bg.forward(48)
        bg.end_fill()


def draw_leaf(t, x, y, angle, size=22, shade="#2E7D32"):
    t.penup()
    t.goto(x, y)
    t.setheading(angle)
    t.pendown()
    t.color("#0F3D15", shade)
    t.begin_fill()
    t.circle(size, 65)
    t.left(115)
    t.circle(size, 65)
    t.end_fill()


def draw_tulsi_plant():
    """घना तुलसी का पौधा"""
    bg.pensize(8)
    bg.pencolor("#3E2723")
    bg.penup()
    bg.goto(POT_X, 0)
    bg.setheading(90)
    bg.pendown()
    bg.forward(190)

    branches = [
        ((POT_X, 25), 145, 95), ((POT_X, 25), 35, 95),
        ((POT_X, 58), 130, 105), ((POT_X, 58), 50, 105),
        ((POT_X, 92), 140, 95), ((POT_X, 92), 40, 95),
        ((POT_X, 128), 125, 80), ((POT_X, 128), 55, 80),
        ((POT_X, 158), 115, 55), ((POT_X, 158), 65, 55),
    ]
    shades = ["#1B5E20", "#2E7D32", "#388E3C", "#43A047", "#1E6B28"]

    for start, angle, length in branches:
        bg.pensize(4)
        bg.pencolor("#4E342E")
        bg.penup()
        bg.goto(start)
        bg.setheading(angle)
        bg.pendown()
        bg.forward(length)

        rad = math.radians(angle)
        for step in [0.3, 0.5, 0.7, 0.9, 1.0]:
            lx = start[0] + length * step * math.cos(rad)
            ly = start[1] + length * step * math.sin(rad)
            bg.pensize(1)
            draw_leaf(bg, lx, ly, angle + 35, 22, random.choice(shades))
            draw_leaf(bg, lx, ly, angle - 35, 22, random.choice(shades))

    bg.pensize(1)
    for _ in range(30):
        lx = POT_X + random.randint(-75, 75)
        ly = random.randint(35, 198)
        draw_leaf(bg, lx, ly, random.randint(15, 165), random.randint(18, 24), random.choice(shades))

    # मंजरी
    for mx, my in [(POT_X, 195), (POT_X - 42, 178), (POT_X + 42, 178),
                   (POT_X - 75, 132), (POT_X + 75, 132)]:
        for i in range(6):
            bg.penup()
            bg.goto(mx, my + i * 7)
            bg.dot(6, "#BCAAA4" if i % 2 == 0 else "#D7CCC8")


def draw_boy_static():
    """लड़का (संध्या आरती के लिए पीले-लाल पारंपरिक वस्त्र में)"""
    bx = BOY_X
    # पूजा आसन
    draw_rect(bg, bx - 75, -232, 150, 18, "#B71C1C", "#FFD54F")

    # पैर
    draw_circle(bg, bx - 22, -212, 10, "#FFCC99", "#D7A176")
    draw_circle(bg, bx + 18, -212, 10, "#FFCC99", "#D7A176")

    # सफेद धोती (सुनहरे बॉर्डर के साथ)
    draw_rect(bg, bx - 32, -210, 64, 100, "#FFF8E1", "#BDBDBD")
    draw_rect(bg, bx - 32, -210, 64, 8, "#FFD700")

    # पीला कुर्ता
    draw_rect(bg, bx - 38, -110, 76, 112, "#FFB300", "#E65100")

    # लाल दुपट्टा
    bg.pensize(7)
    bg.pencolor("#C62828")
    bg.penup()
    bg.goto(bx - 22, 2)
    bg.pendown()
    bg.goto(bx - 22, -92)

    # गर्दन और सिर
    draw_rect(bg, bx - 10, 2, 20, 16, "#FFCC99")
    draw_circle(bg, bx, 48, 32, "#FFCC99", "#D7A176")

    # बाल
    bg.penup()
    bg.goto(bx - 26, 62)
    bg.setheading(60)
    bg.color("#1A1A1A", "#1A1A1A")
    bg.begin_fill()
    bg.circle(-30, 180)
    bg.goto(bx + 18, 48)
    bg.goto(bx - 26, 62)
    bg.end_fill()

    # आँख, तिलक और मुस्कान
    bg.penup()
    bg.goto(bx - 15, 52)
    bg.dot(6, "#1A1A1A")

    bg.pensize(3)
    bg.pencolor("#FF1744")
    bg.penup()
    bg.goto(bx - 26, 56)
    bg.setheading(90)
    bg.pendown()
    bg.forward(11)

    bg.pensize(2)
    bg.pencolor("#5D4037")
    bg.penup()
    bg.goto(bx - 22, 35)
    bg.setheading(-30)
    bg.pendown()
    bg.circle(10, 65)


def draw_garland():
    """चुने हुए स्टाइल के अनुसार माला बनाना"""
    garland_t.clear()
    palettes = [
        ("#FF6F00", "#FFC107"),  # गेंदा (नारंगी-पीला)
        ("#D81B60", "#F48FB1"),  # गुलाब (गुलाबी-लाल)
        ("#FFFFFF", "#FFEB3B"),  # चमेली-गेंदा (सफेद-पीला)
    ]
    c1, c2 = palettes[garland_style % len(palettes)]

    num_flowers = 21
    for i in range(num_flowers):
        x = (POT_X - 90) + (180 / (num_flowers - 1)) * i
        y = 12 - 68 * math.sin(math.pi * i / (num_flowers - 1))
        garland_t.penup()
        garland_t.goto(x, y)
        garland_t.dot(20, c1 if i % 2 == 0 else c2)
        garland_t.dot(9, "#E65100" if i % 2 == 0 else "#C2185B")
        if i % 4 == 2:
            garland_t.goto(x, y - 12)
            garland_t.dot(8, "#2E7D32")


def draw_ui_text():
    bg.penup()
    bg.goto(0, 290)
    bg.color("#FFD54F")
    bg.write("॥ शुभ संध्या तुलसी आरती ॥", align="center", font=("Arial", 26, "bold"))

    bg.goto(0, -352)
    bg.color("#FFE0B2")
    bg.write("[SPACE] पुष्प वर्षा   |   [B] मंदिर की घंटी बजाएँ   |   [M] माला बदलें",
             align="center", font=("Arial", 13, "bold"))


# --- कीबोर्ड कंट्रोल फ़ंक्शंस ---
def shower_flowers():
    for _ in range(18):
        extra_petals.append({
            "x": random.randint(POT_X - 130, POT_X + 130),
            "y": random.randint(240, 340),
            "speed": random.uniform(2.5, 4.8),
            "color": random.choice(["#FF5722", "#FFC107", "#E91E63", "#FFFFFF", "#FF9800"])
        })


def ring_big_bell():
    global bell_swing_energy
    bell_swing_energy = 1.0


def change_garland():
    global garland_style
    garland_style += 1
    draw_garland()


screen.listen()
screen.onkey(shower_flowers, "space")
screen.onkey(ring_big_bell, "b")
screen.onkey(ring_big_bell, "B")
screen.onkey(change_garland, "m")
screen.onkey(change_garland, "M")

# --- स्थिर सीन बनाएँ ---
draw_evening_background()
draw_tulsi_pot_and_kalash()
draw_tulsi_plant()
draw_boy_static()
draw_garland()
draw_ui_text()

# --- डायनामिक पार्टिकल्स तैयार करें ---
stars = [{"x": random.randint(-420, 420), "y": random.randint(120, 325),
          "phase": random.uniform(0, 6.28)} for _ in range(35)]

fireflies = [{"x": random.randint(POT_X - 150, POT_X + 150),
              "y": random.randint(-150, 220),
              "vy": random.uniform(0.6, 1.5),
              "phase": random.uniform(0, 6.28)} for _ in range(16)]

smoke_puffs = [{"x": POT_X + 128, "y": -165 + i * 18, "size": 6 + i * 2} for i in range(6)]

aarti_angle = 0
bell_phase = 0

# --- मुख्य रियल-टाइम एनीमेशन लूप ---
try:
    while True:
        anim.clear()
        flicker = random.randint(-2, 2)

        # 1. टिमटिमाते तारे
        for st in stars:
            st["phase"] += 0.12
            size = 2.5 + 2 * math.sin(st["phase"])
            anim.penup()
            anim.goto(st["x"], st["y"])
            anim.dot(max(1.5, size), "#FFFDE7")

        # 2. ऊपर लटकती हुई मंदिर की बड़ी घंटी (झूलती हुई)
        bell_phase += 0.22
        bell_swing_energy = max(0.08, bell_swing_energy * 0.985)
        bell_angle = math.sin(bell_phase) * 0.55 * bell_swing_energy
        pivot_x, pivot_y = 260, 335
        chain_len = 85
        bx_end = pivot_x + chain_len * math.sin(bell_angle)
        by_end = pivot_y - chain_len * math.cos(bell_angle)

        anim.pensize(4)
        anim.pencolor("#FFD54F")
        anim.penup()
        anim.goto(pivot_x, pivot_y)
        anim.pendown()
        anim.goto(bx_end, by_end)

        # घंटी का शरीर
        draw_circle(anim, bx_end, by_end - 8, 18, "#FFB300", "#FF6F00")
        draw_rect(anim, bx_end - 22, by_end - 26, 44, 12, "#FFC107", "#FF6F00")
        anim.penup()
        anim.goto(bx_end, by_end - 30)
        anim.dot(8, "#E65100")

        # घंटी ज़ोर से बजने पर ध्वनि तरंगें (Sound Waves)
        if bell_swing_energy > 0.35:
            anim.pensize(2)
            anim.pencolor("#FFF59D")
            for r_wave in (32, 46):
                anim.penup()
                anim.goto(bx_end, by_end - 12 - r_wave)
                anim.setheading(0)
                anim.pendown()
                anim.circle(r_wave)

        # 3. लड़के का दायाँ हाथ (आरती की थाली घुमाते हुए)
        aarti_cx, aarti_cy = BOY_X - 108, -22
        tx = aarti_cx + 24 * math.cos(aarti_angle)
        ty = aarti_cy + 24 * math.sin(aarti_angle)

        anim.pensize(13)
        anim.pencolor("#FFB300")
        anim.penup()
        anim.goto(BOY_X - 15, -18)
        anim.pendown()
        anim.goto(tx + 46, ty + 4)
        anim.pensize(9)
        anim.pencolor("#FFCC99")
        anim.goto(tx + 28, ty + 4)

        # पीतल की थाली और दीया
        draw_rect(anim, tx - 35, ty - 4, 70, 9, "#FFD700", "#B8860B")
        draw_rect(anim, tx - 10, ty + 5, 20, 7, "#8D4004")
        anim.penup()
        anim.goto(tx, ty + 18)
        anim.dot(26 + flicker, "#FFB300")  # शाम की सुनहरी चमक
        anim.dot(15 + flicker, "#FF5722")
        anim.dot(8, "#FFFF00")

        # 4. लड़के का बायाँ हाथ (छोटी पूजा घंटी हिलाते हुए)
        hand_shake = math.sin(aarti_angle * 4) * 8
        hx, hy = BOY_X + 52, -45 + hand_shake
        anim.pensize(11)
        anim.pencolor("#FFB300")
        anim.penup()
        anim.goto(BOY_X + 22, -22)
        anim.pendown()
        anim.goto(hx - 10, hy + 10)
        anim.pensize(8)
        anim.pencolor("#FFCC99")
        anim.goto(hx, hy)
        # छोटी घंटी
        anim.penup()
        anim.goto(hx + 6, hy - 10)
        anim.dot(14, "#FFD700")
        anim.goto(hx + 6, hy - 18)
        anim.dot(6, "#FF6F00")

        # 5. ज़मीन के दोनों दीयों की लौ और रोशनी
        for dx in (POT_X - 65, POT_X + 65):
            anim.penup()
            anim.goto(dx, -230)
            anim.dot(32 + flicker, "#FF8F00")
            anim.dot(18 + flicker, "#FF5722")
            anim.dot(9, "#FFFF00")

        # 6. अगरबत्ती का धुआँ
        for s in smoke_puffs:
            s["y"] += 1.6
            s["x"] += math.sin(s["y"] * 0.1) * 0.9
            if s["y"] > -50:
                s["y"] = -165
                s["x"] = POT_X + 128
            anim.penup()
            anim.goto(s["x"], s["y"])
            anim.dot(s["size"], "#90A4AE")

        # 7. सुनहरे उड़ते प्रकाश कण (Sparkles)
        for f in fireflies:
            f["y"] += f["vy"]
            f["phase"] += 0.1
            f["x"] += math.sin(f["phase"]) * 0.8
            if f["y"] > 240:
                f["y"] = -180
                f["x"] = random.randint(POT_X - 140, POT_X + 140)
            anim.penup()
            anim.goto(f["x"], f["y"])
            anim.dot(4 + 2 * math.sin(f["phase"]), "#FFE082")

        # 8. पुष्प वर्षा (Space दबाने पर गिरने वाले फूल)
        for p in extra_petals[:]:
            p["y"] -= p["speed"]
            p["x"] += math.sin(p["y"] * 0.06) * 1.4
            anim.penup()
            anim.goto(p["x"], p["y"])
            anim.dot(9, p["color"])
            if p["y"] < -225:
                extra_petals.remove(p)

        aarti_angle -= 0.11
        screen.update()
        time.sleep(0.035)

except (turtle.Terminator, tk.TclError):
    pass