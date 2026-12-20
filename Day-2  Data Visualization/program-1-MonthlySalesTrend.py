# import pandas as pd
# import numpy as np
import matplotlib.pyplot as plt 
# import seaborn as sns
# import plotly as px

# Monthly Sales Trend
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales = [25000, 30000, 28000, 35000, 40000, 45000]

# Create line chart
plt.plot(months, sales, marker="o", color="blue")

# Add titles and labels.
plt.title("Monthly Sales Trend")
plt.xlabel("Months")
plt.ylabel("Sales (Rs.)")

# Show grid
plt.grid(True)

# Display chart..
plt.show().
