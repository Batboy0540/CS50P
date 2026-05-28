import sys
import requests

API_KEY = "ea9df3314a40c0d8d48458c1a4a630cdf7f275e0df8077fa39dcfbf3b8a442aa"
URL = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        response = requests.get(URL)
        response.raise_for_status()
        data = response.json()

        price = float(data["data"]["priceUsd"])

    except requests.RequestException:
        sys.exit("Error fetching data from API")
    except (KeyError, ValueError):
        sys.exit("Error processing API data")

    total_cost = n * price

    print(f"${total_cost:,.4f}")


if __name__ == "__main__":
    main()