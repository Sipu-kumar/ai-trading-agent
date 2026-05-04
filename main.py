from app.agents.trading_agent import trading_decision

while True:
    print("\n📊 Trading Agent")

    stock = input("Enter stock (e.g., TCS.NS): ")
    start = input("Enter start date (YYYY-MM-DD): ")
    end = input("Enter end date (YYYY-MM-DD): ")

    result = trading_decision(stock, start, end)

    print(result)