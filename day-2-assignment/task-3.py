import plotly.express as px
import matplotlib.pyplot as plt

tips = px.data.tips()
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

axes[0].hist(tips["total_bill"], bins=10, color="lightblue")
axes[0].set_title("Total Bill Distribution")
axes[0].set_xlabel("Total Bill")
axes[0].set_ylabel("Frequency")

axes[1].scatter(tips["total_bill"], tips["tip"], color="orange")
axes[1].set_title("Total Bill vs Tip")
axes[1].set_xlabel("Total Bill")
axes[1].set_ylabel("Tip")

plt.tight_layout()
plt.savefig("tips_plots.png", dpi=150)
plt.show()