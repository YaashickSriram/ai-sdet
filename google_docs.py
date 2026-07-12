import requests
from bs4 import BeautifulSoup


def decode_secret_message(doc_url):
    
    # 1. Download the HTML content of the google doc.
    response = requests.get(doc_url)
    response.raise_for_status()

    # 2. Parsing the table with rows for x-coordinate, character, y-coordinate.
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")

    points = []
    for row in table.find_all("tr"):
        cells = [c.get_text(strip=True) for c in row.find_all(("td", "th"))]
        if len(cells) != 3:
            continue
        x_raw, char, y_raw = cells
        if not (x_raw.isdigit() and y_raw.isdigit()):
            continue  # skips the header row ("x-coordinate", "Character", ...)
        points.append((int(x_raw), char, int(y_raw)))

    if not points:
        return

    # 3. Sizing the grid starting from the largest coordinatess
    max_x = max(x for x, _, _ in points)
    max_y = max(y for _, _, y in points)
    grid = [[" "] * (max_x + 1) for _ in range(max_y + 1)]

    # 4. Place each character. (0, 0) is the top-left corner:
    #    x is placed at the right, y will be at the downward.
    for x, char, y in points:
        grid[y][x] = char

    # 5. Print top row first so the letters read upright.
    for row in grid:
        print("".join(row))


# Calling the function with the test URL:
decode_secret_message(
    "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
)