import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
tips = px.data.tips()
sns.scatterplot(
    data=tips,
    x="total_bill",
    y="tip",
    hue="smoker",
    style="time"
)
plt.title("Bill vs Tip")
plt.show()