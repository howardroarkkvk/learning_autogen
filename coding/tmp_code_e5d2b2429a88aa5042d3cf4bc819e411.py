import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime, timedelta

# Define the tickers
tickers = ["META", "TSLA"]

# Define the date range (e.g., last 1 year)
end_date = datetime.now()
start_date = end_date - timedelta(days=365)

# Fetch the data
data = yf.download(tickers, start=start_date, end=end_date)

# Extract the 'Close' prices
close_prices = data['Close']

# Plotting the data
plt.figure(figsize=(14, 7))
plt.plot(close_prices['META'], label='META Stock Price')
plt.plot(close_prices['TSLA'], label='TSLA Stock Price')

plt.title('META vs. TESLA Stock Price Change (Last 1 Year)')
plt.xlabel('Date')
plt.ylabel('Stock Price (USD)')
plt.legend()
plt.grid(True)
plt.show()

# Display the last few rows of data to show what was plotted
print("\nLast 5 rows of META and TESLA stock prices:")
print(close_prices.tail())