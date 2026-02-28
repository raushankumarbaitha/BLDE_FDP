import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.image as mpimg

# ---------------- INITIAL VALUES ----------------
battery = 100
time_elapsed = 0
position = 0

battery_history = []
time_history = []
mode_history = []

MAX_TIME = 60

# ---------------- LOAD IMAGE ----------------
car_img = mpimg.imread("car1.jpeg")

# ---------------- FIGURE ----------------
fig = plt.figure(figsize=(12,5))
ax_car = fig.add_subplot(1,2,1)
ax_graph = fig.add_subplot(1,2,2)

# ---------------- CAR VIEW ----------------
ax_car.set_xlim(0, 100)
ax_car.set_ylim(0, 50)
ax_car.axis("off")
ax_car.set_title("EV Driving Simulation")

road_y = 10
ax_car.plot([0,100],[road_y,road_y], linewidth=3)

car = ax_car.imshow(car_img, extent=[0,15,road_y,road_y+8])

mode_text     = ax_car.text(5, 46, "", fontsize=11)
speed_text    = ax_car.text(5, 42, "", fontsize=11)
battery_text  = ax_car.text(5, 38, "", fontsize=11)
time_text     = ax_car.text(5, 34, "", fontsize=11)
decision_text = ax_car.text(5, 30, "", fontsize=11)

# ---------------- GRAPH ----------------
ax_graph.set_xlim(0, MAX_TIME)
ax_graph.set_ylim(0, 100)
ax_graph.set_xlabel("Time (minutes)")
ax_graph.set_ylabel("Battery (%)")
ax_graph.set_title("Battery Drain Over Time")

# ---------------- UPDATE FUNCTION ----------------
def update(frame):
    global battery, time_elapsed, position

    if battery <= 0:
        return

    # -------- MODE LOGIC --------
    if frame < 20:
        mode = "ECO"
        speed = 10
        drain = 1
        color = "green"
    elif frame < 40:
        mode = "NORMAL"
        speed = 30
        drain = 2
        color = "blue"
    else:
        mode = "SPORT"
        speed = 60
        drain = 3
        color = "red"

    # -------- BATTERY DRAIN --------
    battery -= drain
    if battery < 0:
        battery = 0

    # -------- TIME & POSITION --------
    time_elapsed += 1
    position += speed * 0.1

    time_history.append(time_elapsed)
    battery_history.append(battery)
    mode_history.append(color)

    car.set_extent([position % 85, (position % 85)+15, road_y, road_y+8])

    # -------- DRAW COLORED GRAPH SEGMENTS --------
    if len(time_history) > 1:
        ax_graph.plot(
            time_history[-2:],
            battery_history[-2:],
            color=mode_history[-1],
            linewidth=3
        )

    # -------- ESTIMATED TIME (60 MIN) --------
    remaining_time = int(battery * 0.6)

    # -------- DECISION --------
    if battery > 40:
        decision = "Drive Normally"
    elif battery > 20:
        decision = "Reduce Speed"
    else:
        decision = "⚠ Go for Charging"

    # -------- TEXT UPDATE --------
    mode_text.set_text(f"Driving Mode: {mode}")
    speed_text.set_text(f"Speed: {speed} km/h")
    battery_text.set_text(f"Battery: {battery:.0f}%")
    time_text.set_text(f"Estimated Time Left: {remaining_time} min")
    decision_text.set_text(f"Decision: {decision}")

# ---------------- ANIMATION ----------------
ani = FuncAnimation(
    fig,
    update,
    frames=MAX_TIME,
    interval=900,
    repeat=False
)

plt.show(block=True)