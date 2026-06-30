# Automated Real-Time Portfolio Analytics Dashboard

A high-performance financial analytics dashboard built with **Streamlit** and **Plotly**. This project demonstrates advanced data engineering concepts such as synchronous API wrapper execution within asynchronous frameworks (`asyncio`), concurrent data fetching, and real-time portfolio risk metrics calculation.

## 🚀 Key Features
- **Asynchronous Data Fetching:** Utilizes `asyncio` and thread-pool executors to fetch live market data from Yahoo Finance concurrently, drastically reducing execution time.
- **Advanced Financial Analytics:** Computes annualized returns and volatility/risk scores on-the-fly using `numpy` and `pandas`.
- **Interactive Visualizations:** Renders high-quality historical price trends dynamically via `plotly`.
- **Modern UI:** Built with a clean, responsive layout using `Streamlit`.

## 📂 Project Structure
```plaintext
crypto-stock-analyzer/
│
├── src/
│   ├── __init__.py          # Package initializer
│   ├── data_fetcher.py      # Asynchronous data fetching (Asyncio)
│   ├── analytics.py         # Financial calculations & risk metrics
│   └── app.py               # Main UI layer (Streamlit)
│
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
