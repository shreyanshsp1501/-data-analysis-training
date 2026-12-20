import seaborn as sns
import matplotlib.pyplot as plt

sns.pairplot(
    iris,
    hue="species",
    vars=["sepal_length", 
          "sepal_width",
         "petal_length",
         "petal_width"]
)
plt.show()