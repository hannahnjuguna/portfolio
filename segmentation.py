import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    'Income':[20,25,30,80,85,90],
    'Spending':[15,20,25,75,80,90]
}

df = pd.DataFrame(data)

kmeans = KMeans(n_clusters=2, random_state=0)
df['Cluster'] = kmeans.fit_predict(df)

print(df)

plt.scatter(df['Income'],
            df['Spending'],
            c=df['Cluster'])
plt.xlabel("Income")
plt.ylabel("Spending")
plt.show()