import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
arr = np.array([1,2,3])
print(arr + 2)
df = pd.DataFrame({'a':[1,2,3], 'b':[4,5,6]})
print(df['a'].mean())
plt.plot([1, 2, 3], [2, 4, 1])
plt.savefig("C:/Users/Akshat Rajput/Desktop/plot.png")
print("Plot saved on Desktop.")

