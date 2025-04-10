import matplotlib.pyplot as plt
import numpy as np
import warnings

# Show all warnings
warnings.filterwarnings('always')

plt.get_cmap()(np.empty((0, ), dtype=np.uint8))
