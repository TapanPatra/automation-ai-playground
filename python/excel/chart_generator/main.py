import pandas as pd
import matplotlib.pyplot as plt

data = {"Month": ["Jan", "Feb", "Mar"], "Sales": [1000, 1500, 1200]}
df = pd.DataFrame(data)
df.plot(x="Month", y="Sales", kind="bar")
plt.savefig("chart.png")
print("Chart saved")
