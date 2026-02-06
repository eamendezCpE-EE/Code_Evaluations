import requests
from bs4 import BeautifulSoup

# Need to extract table from google doc first
def get_google_doc_table(url):
    response = requests.get(url)
    if response.status_code != 200:
        print("Failed to retrieve the document.")
        return

    # BeautifulSoup parses html code
    soup = BeautifulSoup(response.text, 'html.parser')

    # retrieve all tables from parser
    tables = soup.find_all('table')
    
    return tables

#Need to sort table into x-y coordinates for printing purposes
def sort_table(tables):
    # Get the first table and its rows
    rows = tables[0].find_all('tr')
    
    data = []
    # Skip the header row
    for row in rows[1:]:
        cols = row.find_all('td')
        # Convert unicode to text and convert coordinates to int
        # [x, char, y]
        x = int(cols[0].get_text().strip())
        char = cols[1].get_text().strip()
        y = int(cols[2].get_text().strip())
        
        data.append([x, y, char])

    # This sorts primarily by x, then by y. 0,0 ; 0,1 ; 1,0 ; 1,1
    data.sort(key=lambda row: (row[0], row[1]))
    
    return data

def print_text(sorted_data):
    # Establish grid boundary
    max_x = max(row[0] for row in sorted_data)
    max_y = max(row[1] for row in sorted_data)

    # Initialize grid for text
    grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]
    # Instert Unicode
    for x, y, char in sorted_data:
        grid[y][x] = char

    # Print the grid (top to bottom), but need to reverse because example F is rseversed
    for row in reversed(grid):
        print("".join(row))


# Test code
url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
doc_table = get_google_doc_table(url)
sorted_table = sort_table(doc_table)
print_text(sorted_table)
