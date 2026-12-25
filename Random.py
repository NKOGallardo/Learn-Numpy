import numpy as np

rng = np.random.default_rng()

Emojes = np.array(["😎", "🤩", "👾", "🌍", "✔"])
Emojes = rng.choice(Emojes, size=(3, 6))
print(Emojes)