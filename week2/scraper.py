# scraper.py

# Import necessary libraries
import requests
from bs4 import BeautifulSoup
import csv
import os

# Define the URL of the website you want to scrape
# REMEMBER TO REPLACE THIS URL WITH YOUR CHOSEN WEBSITE
URL = "http://books.toscrape.com/" # A simple, public site for practice
BASE_URL = "http://books.toscrape.com/catalogue/"

# Function to scrape data
def scrape_books(url):
    """
    Scrapes book titles, prices, and ratings from a web page.
    """
    print(f"Scraping data from: {url}")
    
    # Send a GET request to the website
    try:
        response = requests.get(url)
        # Check if the request was successful
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
        return []

    # Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Find all articles with class "product_pod", as each represents a book
    books = soup.find_all('article', class_='product_pod')
    
    scraped_data = []
    
    # Loop through each book to extract information
    for book in books:
        # Extract the title
        title_tag = book.find('h3').find('a')
        title = title_tag['title'] if title_tag else "N/A"
        
        # Extract the price
        price_tag = book.find('p', class_='price_color')
        price = price_tag.get_text() if price_tag else "N/A"
        
        # Extract the rating
        rating_tag = book.find('p', class_='star-rating')
        rating = rating_tag['class'][1] if rating_tag else "N/A"
        
        scraped_data.append({
            'title': title,
            'price': price,
            'rating': rating
        })

    return scraped_data

# Function to save data to a CSV file
def save_to_csv(data, filename):
    """
    Saves a list of dictionaries to a CSV file.
    """
    if not data:
        print("No data to save.")
        return

    # Get the field names (column headers) from the first dictionary
    fieldnames = data[0].keys()
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        # Write the header row
        writer.writeheader()
        
        # Write the data rows
        writer.writerows(data)
    
    print(f"Data successfully saved to {filename}")

if __name__ == "__main__":
    # Scrape data from the main page
    all_books = scrape_books(URL)
    
    # Check if there are multiple pages to scrape
    # This is a common pattern for many websites
    next_page_tag = BeautifulSoup(requests.get(URL).content, 'html.parser').find('li', class_='next')
    while next_page_tag:
        next_page_relative_url = next_page_tag.find('a')['href']
        next_page_full_url = os.path.join(BASE_URL, next_page_relative_url)
        all_books.extend(scrape_books(next_page_full_url))
        
        # Update the next_page_tag for the next iteration
        next_page_tag = BeautifulSoup(requests.get(next_page_full_url).content, 'html.parser').find('li', class_='next')

    # Save the scraped data to a CSV file
    save_to_csv(all_books, 'scraped_data.csv')

