import json
import requests
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com"

try:
    response = requests.get(url)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        quote_elements = soup.find_all('div', class_='quote')
        
        scraped_quotes = []
        albert_einstein_quotes = []
        for element in quote_elements:
            text = element.find('span', class_='text').text
            author = element.find('small', class_='author').text
            scraped_quotes.append({"quote": text, "author": author})
            if author == 'Albert Einstein':
                albert_einstein_quotes.append(text)
        print("Quotes by Albert Einstein:")
        for q in albert_einstein_quotes:
            print(f"- {q}")

        with open('quotes.json', 'w') as file:
            json.dump(scraped_quotes, file, indent=4)
            
        print(f"\nTotal number of quotes scraped: {len(scraped_quotes)}")
        
except Exception as e:
    print(f"An error occurred during scraping: {e}")
