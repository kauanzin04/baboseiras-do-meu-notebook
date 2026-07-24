import warnings
warnings.filterwarnings("ignore", category=UserWarning)

import gymnasium as gym

env = gym.make("CartPole-v1", render_mode="human")

obs, _ = env.reset()

while True:
    action = env.action_space.sample()
    obs, reward, terminated, truncated, _ = env.step(action)

    if terminated or truncated:
        obs, _ = env.reset()
