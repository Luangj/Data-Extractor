import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import style
from bs4 import BeautifulSoup  
import datetime as dt
import yfinance as yf

style.use('ggplot')

#start = dt.datetime(2025,1,1)
#end = dt.datetime(2025,3,31)

#df = yf.download('TSLA',start,end)

#df.to_csv('tsla.csv')

df = pd.read_csv('tsla.csv', parse_dates =[0], index_col = 0 ) 
df = df.apply(pd.to_numeric, errors = 'coerce')

print(df.dtypes)

df['Volume'].plot(title = ' Tesla Stock Data') #currently focusing on volume


plt.show()
