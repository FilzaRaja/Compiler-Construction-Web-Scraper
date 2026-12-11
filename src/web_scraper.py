import requests
import re
from bs4 import BeautifulSoup
import json

# Function to extract product details
def get_product_details(url):
    try:
        response = requests.get(url)
        if response.status_code != 200:
            print("Failed to fetch the webpage. Status code:", response.status_code)
            return {}

        html_content = response.text
        soup = BeautifulSoup(html_content, "html.parser")

        # Extract Title
        title_match = soup.find("h1")
        title = title_match.text.strip() if title_match else "No title found"

        # Extract Price
        price_match = re.search(r"\$(\d+\.\d+)", html_content)
        price = float(price_match.group(1)) if price_match else None

        # Extract Reviews (average rating)
        review_match = re.search(r"(\d+\.\d+) out of 5 stars", html_content)
        average_rating = review_match.group(1) if review_match else "No rating found"

        # Extract Sold Count
        sold_match = re.search(r"([\d,]+) sold", html_content)
        sold_count = int(sold_match.group(1).replace(",", "")) if sold_match else None

        # Extract Product ID
        product_id_match = re.search(r'/itm/(\d+)', url)
        product_id = product_id_match.group(1) if product_id_match else "No ID found"

        # Extract Individual Reviews
        reviews = [
            review.text.strip()
            for review in soup.find_all("div", class_="review-text")
        ]

        return {
            "Product ID": product_id,
            "Title": title,
            "Price": price,
            "Average Rating": average_rating,
            "Sold Count": sold_count,
            "Individual Reviews": reviews,
        }
    except Exception as e:
        print("An error occurred:", e)
        return {}

# Function to save product details to a file
def save_to_file(product_details):
    with open("products.json", "a") as file:
        json.dump(product_details, file, indent=4)
        file.write("\n")

# Main Program
if __name__ == "__main__":
    url = input("Enter the product URL: ")
    product_details = get_product_details(url)

    if product_details:
        print("\nProduct Details:")
        print(json.dumps(product_details, indent=4))
        save_to_file(product_details)
        print("\nProduct details saved to 'products.json'")
    else:
        print("No product details found or unable to fetch data.")
