import requests

def fetch_stocks(limit):
    if(limit<0 or limit>1906):
        raise ValueError("Limit must be between 0 and 1906.")
    
    url = f"https://api.freeapi.app/api/v1/public/stocks?limit={limit}"
    response = requests.get(url)
    result = response.json()

    if result["statusCode"] == 200 and "data" in result:
        stocks = result["data"]["data"]
        if(len(stocks) > 0):
            for stock in stocks:
                print(f"{stock["Name"]} of symbol {stock["Symbol"]} with Market Cap {stock["MarketCap"]} with Current price {stock["CurrentPrice"]}, with high]low as {stock["HighLow"]} has ROE {stock["ROE"]} \n")

        else:
            print("No stocks data found in the response.")

    else:
        raise Exception("Failed to fetch data.")


def main():
    try:
        limit = int(input("How many stocks do you want to fetch? : "))
        fetch_stocks(limit)

    except Exception as e:
        print("An error occurred : ",str(e))                    

if __name__ == "__main__":
    main()        