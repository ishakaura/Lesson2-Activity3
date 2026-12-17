
import numpy as np

# Puppies data
puppies = np.array([
    2, 3, 4, 5, 6,
    7, 8, 9, 10, 12
])

# Random sampling
sample = np.random.choice(
    puppies,
    size=5,
    replace=False
)

print("Original Puppies Data:")
print(puppies)

print("\nRandom Sample of Puppies:")
print(sample)

print("\nSample Mean:")
print(np.mean(sample))
