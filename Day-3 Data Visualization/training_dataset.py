import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

np.random.seed(42)

df = pd.DataFrame({
    "month": ["jan","feb","mar","apr","may","jun",
              "jul","aug","sep","oct","nov","dec"],
    "north": [120,135,150,160,175,190,200,210,225,240,255,270],
    "south": [100,110,125,140,150,165,175,190,205,220,230,250],
    "east": [80,95,105,120,135,145,160,175,185,200,215,230],
    "west": [90,100,115,130,140,155,170,180,195,210,225,245],
    "marketing_spend": [20,25,28,30,32,35,38,40,42,45,48,50],
    "customers": [200,240,280,310,350,390,420,460,490,530,570,610]
})

df["total_sales"] = df[["north","south","east","west"]].sum(axis=1)
df["profit"] = (df["total_sales"] * 0.20).round(2)

print(df)

print(df[["north","south","east","west"]].agg(["sum","mean","min","max","count"]))
 
# bar chart
 
regions = ["north", "south", "east", "west"]
sales = [120,100,80,90]

plt.figure(figsize=(9,5))
plt.bar(regions, sales, color="steelblue")
plt.title("regional sales comparison")
plt.xlabel("regions")
plt.ylabel("sales(in thousands)")
plt.grid(axis="y", alpha=0.3)
plt.show()
 

 
# grouped barchart

jan =[120,100,80,90]
feb =[135,110,95,100]
mar =[150,125,105,115]

x = np.arange(len(regions))

plt.figure(figsize=(10,5))
width = 0.25

plt.bar(x-width,jan,width,label="jan")
plt.bar(x,feb,width,label="feb")
plt.bar(x+width,mar,width,label="mar")

plt.title("jan vs feb vs mar")
plt.xlabel("regions")
plt.ylabel("sales(in thousands)")
plt.xticks(x,regions)
plt.legend()
plt.show()

# combined charts

plt.figure(figsize=(9,5))
plt.bar(regions, jan,label="january")
plt.bar(regions,feb,bottom=jan,label="feburary")
plt.title("combined sales by region")
plt.ylabel("sales(thousabds)")
plt.legend()
plt.show()

# linechart

plt.figure(figsize=(11, 5))
plt.plot(df["month"], df["total_sales"], marker="o",
         linestyle="-", linewidth=2, color="green", label="Total Sales")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (₹ thousands)")
plt.legend()

plt.grid(alpha=0.3)
plt.show()

# multiple linecharts

plt.figure(figsize=(11, 6))
for region in ["north", "south", "east", "west"]:
    plt.plot(df["month"], df[region], marker="o", label=region )
    plt.title("regional sales performance")
    plt.xlabel("Month")
    plt.ylabel("Sales (₹ thousands)")
    plt.legend()

plt.grid(alpha=0.3)
plt.show()
