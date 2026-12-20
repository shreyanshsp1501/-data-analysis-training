import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
sns.countplot(
            data=tips,
             x="day",
             order=["Thur", "Fri", "Sat", "Sun"],
             color="Skyblue")

plt.title("Number of Customers by Day")
plt.xlabel("Day")
plt.ylabel("Number of Records")

plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(data=tips, x="day", y="total_bill")

plt.title("Average Bill by Day")
plt.xlabel("Day")
plt.ylabel("Average Total Bill")

plt.show()

avg_bill = tips.groupby("day")["total_bill"].mean()
print(avg_bill)
print("Highest average bill day:", avg_bill.idxmax())
