# filename: plot_stock_prices.py
import yfinance as yf
import matplotlib.pyplot as plt
import time

# Fetch historical stock price data with retry mechanism
def fetch_stock_data(ticker, start_date, end_date, retries=3, delay=5):
    for attempt in range(retries):
        try:
            stock_data = yf.download(ticker, start=start_date, end=end_date, progress=False)
            return stock_data
        except Exception as e:
            print(f"Error fetching '{ticker}' data: {e}. Retrying {attempt + 1}/{retries}...")
            time.sleep(delay)
    raise Exception(f"Failed to fetch data for {ticker} after {retries} attempts.")

def main():
    # Define the stock tickers
    meta_ticker = "META"
    tesla_ticker = "TSLA"
    
    # Define time period
    start_date = "2022-01-01"
    end_date = "2023-01-01"
    
    # Fetch stock price data
    try:
        meta_data = fetch_stock_data(meta_ticker, start_date, end_date)
        tesla_data = fetch_stock_data(tesla_ticker, start_date, end_date)
    except Exception as e:
        print(f"Failed to fetch stock data: {e}")
        return
    
    # Calculate percentage price change for META and TESLA
    meta_data["Price Change %"] = meta_data["Close"].pct_change() * 100
    tesla_data["Price Change %"] = tesla_data["Close"].pct_change() * 100
    
    # Plot the percentage price change
    plt.figure(figsize=(12, 6))
    plt.plot(meta_data.index, meta_data["Price Change %"], label="META", alpha=0.7)
    plt.plot(tesla_data.index, tesla_data["Price Change %"], label="TESLA", alpha=0.7)
    
    # Add labels, title, and legend
    plt.xlabel("Date")
    plt.ylabel("Price Change (%)")
    plt.title("META vs TESLA Stock Price Change (%)")
    plt.legend()
    plt.grid()
    
    # Show the plot
    plt.show()

# Run the script
if __name__ == "__main__":
    main()