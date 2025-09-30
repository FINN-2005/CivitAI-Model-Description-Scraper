

'''

Before running, install:
    1. Beautifulsoup4               'pip install Beautifulsoup4'
    2. selenium                     'pip install selenium'

'''



import csv
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Set up headless Selenium browser
options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)

# Input/output CSV paths
input_csv = 'input.csv'
output_csv = 'output.csv'

# Read input URLs
with open(input_csv, 'r', newline='', encoding='utf-8') as infile, \
     open(output_csv, 'w', newline='', encoding='utf-8') as outfile:

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # Write header
    writer.writerow(['URL', 'Title', 'Description'])

    for row in reader:
        url = row[0]
        print(f"Scraping: {url}")

        try:
            driver.get(url)
            time.sleep(5)  # Allow JavaScript to load

            soup = BeautifulSoup(driver.page_source, 'html.parser')

            # Extract title
            title_tag = soup.find("div", class_="mantine-Group-root mantine-yoffm")
            title = "Not found"
            if title_tag:
                inner_group = title_tag.find("div", class_="mantine-Group-root mantine-1qzmwm2")
                if inner_group:
                    h1 = inner_group.find("h1", class_="mantine-Text-root mantine-Title-root mantine-1ri9n39")
                    if h1:
                        title = h1.get_text(strip=True)

            # Extract description
            desc_container = soup.find("div", class_="mantine-ContainerGrid-col mantine-1iztkyj")
            if desc_container:
                spoiler = desc_container.find("div", class_="mantine-150s3z1 mantine-Spoiler-content")
                if spoiler:
                    desc = spoiler.find("div", class_="mantine-TypographyStylesProvider-root mantine-1uhluxa")
                    description_text = ' '.join(desc.stripped_strings) if desc else "Not found"
                else:
                    description_text = "Not found"
            else:
                description_text = "Not found"

        except Exception as e:
            print(f"Error scraping {url}: {e}")
            title = "Error"
            description_text = "Error"

        # Write the Title, URL, and Description
        writer.writerow([url, title, description_text])

driver.quit()
print("Done.")
