import pandas as pd
from sklearn.linear_model import LinearRegression

sales = {
    'Month':[1,2,3,4,5,6],
    'Sales':[100,120,130,150,170,190]
}

df = pd.DataFrame(sales)

X = df[['Month']]
y = df['Sales']

model = LinearRegression()
model.fit(X,y)

future_month = pd.DataFrame({'Month':[7]})
prediction = model.predict(future_month)

print("Forecast Sales:", prediction[0])

import matplotlib.pyplot as plt

plt.plot(df['Month'], df['Sales'], marker='o')
plt.scatter(7, prediction[0], color='red')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.title('Sales Forecasting')
plt.show()