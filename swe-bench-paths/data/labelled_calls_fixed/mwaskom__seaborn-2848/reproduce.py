import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Load the iris dataset
iris = sns.load_dataset("iris")
# The hue column contains three different species; here we want to plot two
sns.pairplot(iris, hue="species", hue_order=["setosa", "versicolor"])
