import numpy as np
from ev_environment import EVEnvironment
from dqn_agent import DQNAgent
from animation import animate_car
from reward_plot import plot_rewards

# -------------------------------------------------
# INITIALIZATION
# -------------------------------------------------
env = EVEnvironment()
agent = DQNAgent()

episodes = 200
rewards = []

signal_names = ["LEFT", "RIGHT", "UTURN", "BRAKE", "ACCELERATE"]

# -------------------------------------------------
# TRAINING PHASE (DQN)
# -------------------------------------------------
print("Training DQN Agent...")

for episode in range(episodes):
    state_index = env.reset()
    state = np.eye(5)[state_index].reshape(1, 5)

    action = agent.act(state)

    next_state_index, reward, done = env.step(state_index, action)
    next_state = np.eye(5)[next_state_index].reshape(1, 5)

    agent.train(state, action, reward, next_state)
    rewards.append(reward)

print("DQN Training Completed Successfully ✅")

# -------------------------------------------------
# REWARD GRAPH
# -------------------------------------------------
plot_rewards(rewards)

# -------------------------------------------------
# FINAL ACTION SEQUENCE FOR SIMULATION
# (Clear, non-overlapping, realistic flow)
# -------------------------------------------------
actions_for_animation = [
    "START",        # Vehicle ignition
    "ACCELERATE",   # Forward motion
    "LEFT",         # Left turn
    "RIGHT",        # Right turn
    "BRAKE",        # Temporary stop
    "UTURN",        # Forward extension
    "REVERSE",      # Clear reverse back
    "STOP"          # Final stop at start position
]

print("\nStarting EV Direction Control Simulation")
print("Action Sequence:")
print(actions_for_animation)

# -------------------------------------------------
# RUN TIME-BASED ROAD SIMULATION (ONCE)
# -------------------------------------------------
animate_car(actions_for_animation)