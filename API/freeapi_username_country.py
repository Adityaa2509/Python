import requests

def fetch_randomUser():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url)
    result = response.json()
    print(result["statusCode"])
    if result["statusCode"] == 200 :
        if result["data"]["login"] and result["data"]["login"]["username"]:
            print("Username : ",result["data"]["login"]["username"])
        else:
            print("Username not found in the response.")

        if result["data"]["location"] and result["data"]["location"]["country"]:
            print("country : ",result["data"]["location"]["country"])
        else:
            print("Country not found in the response.")
                
    else:
        print("Failed to fetch data.")

def main():
    try:
        fetch_randomUser()
    except Exception as e:
        print("An error occured: ",str(e))    


if __name__ == "__main__":
    main()