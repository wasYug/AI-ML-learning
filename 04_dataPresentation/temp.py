import numpy as np
np.random.seed(0)
data = np.random.normal(70, 10, 1_00_000)
np.savetxt("data.txt", data)

