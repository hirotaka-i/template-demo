import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

d = pd.read_csv('data/FoxInsight_01Nov2024/About.csv')
# plot HightCm vs WeightKg of d and save the plot to the report
plt.scatter(d.HeightCm, d.WeightKgs)
plt.xlabel('Height (cm)')
plt.ylabel('Weight (kg)')
plt.title('Height vs Weight')
plt.savefig('report/height_vs_weight.png')