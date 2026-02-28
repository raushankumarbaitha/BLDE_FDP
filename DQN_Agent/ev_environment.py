import random

class EVEnvironment:
    def __init__(self):
        self.signals = ["LEFT", "RIGHT", "UTURN", "BRAKE", "ACCELERATE"]
        self.state_size = 5
        self.action_size = 5

    def reset(self):
        return random.randint(0, 4)

    def step(self, state, action):
        reward = 10 if state == action else -10
        done = True
        next_state = self.reset()
        return next_state, reward, done