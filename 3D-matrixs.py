import numpy as np

array = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                  [['J', 'K', 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R']],
                  [['S', 'J', 'U'], ['V', 'W', 'X'], ['Y', 'Z', '_']]])

word = array[0, 1, 2] + array[2, 0, 2] + array[1, 1, 1]

print(word)
