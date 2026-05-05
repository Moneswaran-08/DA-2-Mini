Data Preprocessing (preprocessing.py)
import pandas as pd import numpy as np
def preprocess_data(df):
df = df.copy()
# Convert Date column to datetime df['Date'] = pd.to_datetime(df['Date'])

# Sort data by date
df = df.sort_values('Date')
# Handle missing values df = df.dropna()

# Calculate Daily Returns
df['Returns'] = df['Close'].pct_change()

# Drop NaN values after returns calculation df = df.dropna()

return df

Model Training (model.py)
import numpy as np
def calculate_volatility(df):
# Standard deviation of returns volatility = np.std(df['Returns'])
print(f"Volatility (Standard Deviation): {volatility:.4f}") return volatility
 
Visualization (visualization.py)
import matplotlib.pyplot as plt import seaborn as sns

# Stock Price Trend
def plot_price_trend(df): plt.figure(figsize=(10,5)) plt.plot(df['Date'], df['Close']) plt.title("Stock Price Trend") plt.xlabel("Date") plt.ylabel("Closing Price") plt.show()
# Returns Distribution
def plot_returns_distribution(df): plt.figure(figsize=(8,5)) sns.histplot(df['Returns'], bins=20, kde=True) plt.title("Returns Distribution")
plt.show()

# Rolling Volatility
def plot_rolling_volatility(df):
df['Rolling_Volatility'] = df['Returns'].rolling(window=5).std()

plt.figure(figsize=(10,5)) plt.plot(df['Date'], df['Rolling_Volatility'])
plt.title("Rolling Volatility (5-Day Window)") plt.xlabel("Date")
plt.ylabel("Volatility") plt.show()

Flask Backend (app.py — Key Routes)
from flask import Flask, request, jsonify, render_template import pandas as pd
import numpy as np app = Flask( name )
@app.route('/') def home():
return render_template("index.html")

@app.route('/predict', methods=['POST'])
 
def predict():
data = request.form['prices'] # comma-separated values prices = list(map(float, data.split(',')))
returns = pd.Series(prices).pct_change().dropna() volatility = np.std(returns)
return render_template("index.html", result=f"Volatility: {volatility:.4f}") @app.route('/api/predict', methods=['POST'])
def api_predict():
data = request.get_json() prices = data['prices']
returns = pd.Series(prices).pct_change().dropna() volatility = np.std(returns)
return jsonify({"volatility": float(volatility)}) if  name	== ' main ':
app.run(debug=True)

Main Execution (main.py)
import pandas as pd
from preprocessing import preprocess_data from model import calculate_volatility
from visualization import *
# Load dataset
df = pd.read_csv("stock_data.csv")

# Preprocess data
df = preprocess_data(df)

# Calculate volatility
volatility = calculate_volatility(df)

# Visualizations plot_price_trend(df) plot_returns_distribution(df) plot_rolling_volatility(df)
