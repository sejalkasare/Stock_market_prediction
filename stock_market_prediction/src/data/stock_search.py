import yfinance as yf


# Common Indian + US stock mappings.
# We will expand this later.
STOCK_MAP = {
    "tata motors": "TATAMOTORS.NS",
    "tcs": "TCS.NS",
    "tata consultancy services": "TCS.NS",
    "reliance": "RELIANCE.NS",
    "reliance industries": "RELIANCE.NS",
    "infosys": "INFY.NS",
    "infy": "INFY.NS",
    "hdfc bank": "HDFCBANK.NS",
    "icici bank": "ICICIBANK.NS",
    "sbi": "SBIN.NS",
    "state bank of india": "SBIN.NS",
    "itc": "ITC.NS",
    "wipro": "WIPRO.NS",
    "apple": "AAPL",
    "microsoft": "MSFT",
    "tesla": "TSLA",
}


def find_ticker(company_name: str) -> str:
    """
    Find a ticker from a company name or ticker symbol.
    """

    if not company_name or not company_name.strip():
        raise ValueError("Company name cannot be empty.")

    query = company_name.strip().lower()

    # Direct mapping
    if query in STOCK_MAP:
        return STOCK_MAP[query]

    # Already looks like a ticker
    if "." in query or query.isupper():
        return company_name.strip().upper()

    raise ValueError(
        f"Could not find ticker for '{company_name}'. "
        "Please enter a company name or valid ticker."
    )


def validate_ticker(ticker: str) -> bool:
    """
    Check whether Yahoo Finance returns data for the ticker.
    """

    try:
        data = yf.download(
            ticker,
            period="5d",
            auto_adjust=True,
            progress=False
        )

        return data is not None and not data.empty

    except Exception:
        return False


if __name__ == "__main__":

    company = "Reliance Industries"

    ticker = find_ticker(company)

    print("Company:", company)
    print("Ticker:", ticker)

    if validate_ticker(ticker):
        print("Status: VALID")
    else:
        print("Status: INVALID")