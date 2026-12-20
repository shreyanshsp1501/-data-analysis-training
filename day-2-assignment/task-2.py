import plotly.express as px
import matplotlib.pyplot as plt

tips = px.data.tips()
avg_tip = tips.groupby("day")["tip"].mean().reindex(["Thur", "Fri", "Sat", "Sun"])

print(avg_tip)

plt.figure(figsize=(8, 5))
plt.bar(avg_tip.index, avg_tip.values, color="skyblue")

plt.title("Average Tip by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip")

plt.show()

print("Highest average tip day:", avg_tip.idxmax())