import pandas as pd
import matplotlib.pyplot as plt



##Line chart

months =["Jan","Feb","Mar","Apr","May","Jun"]
sales =[12,15,14,18,22,25]

plt.figure(figsize=(8,5))

plt.plot(months,sales,marker="o",linestyle="-")

plt.title("Month sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("line_chart.png")
plt.show()

