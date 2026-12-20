import plotly.express as px
fig1 = px.box(
    tips,
    x="day",
    y="total_bill",
    color="sex",
    title="Total Bill by Day")

fig1.show()

fig2 = px.histogram(
    tips,
    x="total_bill",
    color="time",
    nbins=15,
    title="Distribution of Total Bills"
)
fig2.show()