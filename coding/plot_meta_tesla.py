# filename: plot_meta_tesla.py

import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd

# Step 1: Download historical stock data for META and TSLA
# Set the time period to the last 1 year
tickers = ['META', 'TSLA']  # Meta (Facebook) and Tesla
data = yf.download(tickers, start="2022-10-01", end="2023-10-01")['Close']

# Step 2: Calculate daily percentage change in price
price_change = data.pct_change() * 100  # Multiply by 100 to get percentages

# Step 3: Plot the data
plt.figure(figsize=(12, 6))
plt.plot(price_change['META'], label='META', linestyle='-', marker=None)
plt.plot(price_change['TSLA'], label='TSLA', linestyle='-', marker=None)

# Customize the plot
plt.title('META and Tesla Daily Stock Price Change (1-Year)', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Daily % Change', fontsize=12)
plt.legend()
plt.grid(True)
plt.tight_layout()

# Show the chart
plt.show()