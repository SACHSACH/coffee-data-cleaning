# %%
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# % matplotlib inline

# %%
coffe_df = pd.read_csv(r"Desktop/kaggle/Coffe_sales.csv")
# %%
df = pd.DataFrame(coffe_df)
df
# %%
df['Date'] = pd.to_datetime(df['Date'])
# %%
df.dtypes
# %%
df.isna().sum()
# %%
df.duplicated().sum()
# %%
# sales by coffee type(top selling drinks)
df.sample()
# %%
df['Time'] = pd.to_datetime(df['Time'])
df.dtypes
# %%
df.groupby('coffee_name')['money'].sum().plot(kind = 'bar', title='Total revenue by coffee type')
plt.show()
# %%
df.groupby('hour_of_day')['money'].sum().plot(kind='bar', title='Total revenue  by hour_of_day')
plt.grid()
plt.show()
# %%
# Total revenue by time of day
df.groupby('Time_of_Day')['money'].sum().plot(kind='bar', title='Total revenue by time of day')
plt.show()
# %%
# Total revenue by weekday
df.groupby('Weekday')['money'].sum().loc[['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']].plot(kind='bar', title='Total revenue by weekday')
plt.show()
# %%
df.groupby('Month_name')['money'].sum().loc[['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']].plot(kind='bar', title='Total Revenue by Month')
plt.show()
# %%
df.groupby('cash_type')['money'].sum().plot(kind='pie', autopct='%1.1f%%', title='Preffered payment method')
plt.show()
# %%
df.set_index('Date').resample('D')['money'].sum().plot(title='Daily revenue trends over time')
plt.show()
# %%
df.set_index('Date').resample('ME')['money'].sum().plot(title='Monthly revenue trends over time')
plt.show()

# %%
import seaborn as sns
import matplotlib.pyplot as plt

heatmap_data = df.groupby(['Weekday', 'hour_of_day'])['money'].sum().unstack()


heatmap_data = heatmap_data.reindex(columns=range(df['hour_of_day'].min(), df['hour_of_day'].max() + 1))

weekday_order = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
heatmap_data = heatmap_data.reindex(index=weekday_order)

plt.figure(figsize=(24, 10)) 
sns.heatmap(heatmap_data, cmap='YlGnBu', annot=True, fmt=".1f", linewidths=.5)
plt.title('Total Revenue by Weekday and Hour of Day')
plt.xlabel('Hour of Day')
plt.ylabel('Weekday')
plt.show()
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%
# %%

