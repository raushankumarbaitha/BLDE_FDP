import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle

def animate_car(actions):
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 14)

    # Road center line
    ax.plot([0, 20], [7, 7], color="black", linewidth=3)

    # Start position
    start_x, start_y = 9.5, 6.6
    car_x, car_y = start_x, start_y

    car = Rectangle((car_x, car_y), 1.2, 0.7, color="red")
    ax.add_patch(car)

    action_text = ax.text(0.5, 13.2, "", fontsize=12)

    speed = 0.08
    base_frames = 40       # 2 seconds
    reverse_frames = 80    # 4 seconds for reverse

    action_index = 0
    frame_in_action = 0

    def update(frame):
        nonlocal car_x, car_y, action_index, frame_in_action

        action = actions[action_index]

        # ---------------- ACTION LOGIC ----------------
        if action == "START":
            pass

        elif action == "ACCELERATE":
            car_y += speed

        elif action == "LEFT":
            car_x -= speed

        elif action == "RIGHT":
            car_x += speed

        elif action == "BRAKE":
            pass

        elif action == "UTURN":
            car_y += speed

        elif action == "REVERSE":
            car_y -= speed   # clear backward motion

        elif action == "STOP":
            car_x, car_y = start_x, start_y

        # ---------------- FRAME CONTROL ----------------
        frame_in_action += 1

        # Decide duration dynamically
        current_action_frames = reverse_frames if action == "REVERSE" else base_frames

        if frame_in_action >= current_action_frames:
            frame_in_action = 0
            action_index = min(action_index + 1, len(actions) - 1)

        # ---------------- BOUNDARY ----------------
        car_x = max(0.5, min(car_x, 18))
        car_y = max(0.5, min(car_y, 13))

        car.set_xy((car_x, car_y))
        action_text.set_text(f"Action: {action}")

        return car, action_text

    ani = FuncAnimation(
        fig,
        update,
        frames=1000,   # enough frames for full flow
        interval=50,
        repeat=False
    )

    plt.title("EV Direction Control – Clear Reverse to Stop Flow")
    plt.show()