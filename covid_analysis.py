

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


df = pd.read_csv("covid_19_clean_complete.csv")


print(df.head())
print(df.info())


df['Date'] = pd.to_datetime(df['Date'])


df = df.dropna(subset=['Country/Region', 'Confirmed', 'Deaths', 'Recovered'])


global_data = df.groupby('Date')[['Confirmed', 'Deaths', 'Recovered']].sum().reset_index()


sns.set_style("whitegrid")
plt.figure(figsize=(12,6))
plt.plot(global_data['Date'], global_data['Confirmed'], label='Confirmed', color='blue')
plt.plot(global_data['Date'], global_data['Deaths'], label='Deaths', color='red')
plt.plot(global_data['Date'], global_data['Recovered'], label='Recovered', color='green')
plt.title('Global COVID-19 Daily Trends')
plt.xlabel('Date')
plt.ylabel('Number of Cases')
plt.legend()
plt.show()


sns.lmplot(x='Date', y='Confirmed', data=global_data, aspect=2, line_kws={'color':'orange'})
plt.title('Trend of Confirmed Cases')
plt.show()


fig = px.line(global_data, x='Date', y=['Confirmed', 'Deaths', 'Recovered'], 
              title='Global COVID-19 Daily Trends', labels={'value':'Cases', 'variable':'Category'})
fig.show()

