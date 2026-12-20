import plotly.express as px
import matplotlib.pyplot as plt

plt.figure(figsize=(9,5))
sns.boxplot(
    data=tips,
    x="day",
    y="total_bill",
)

plt.title("Total Bill Distribution by day")
plt.xlabel("day")
plt.ylabel("total_bill")
plt.show()
median_bill = tips.groupby("day")["total_bill"].median()
print(median_bill)

print("Day with the highest median bill:", median_bill.idxmax())