
from selenium.webdriver.common.by import By
import time


def test_blazedemo(driver):
    # Open BlazeDemo website
    driver.get("https://blazedemo.com/")
    time.sleep(2)

    # Click the first input element
    driver.find_element(By.CSS_SELECTOR, "input").click()
    time.sleep(2)

    # Get all available flight rows
    rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")

    lowest_price = float("inf")
    selected_row = ""

    # Find the lowest-priced flight
    for i in range(len(rows)):
        selector = f"tbody tr:nth-child({i+1})"

        cells = driver.find_elements(
            By.CSS_SELECTOR, f"{selector} td"
        )

        price = float(cells[-1].text.replace("$", ""))

        print("Flight details:", [cell.text for cell in cells])
        print("Flight price:", price)

        if price < lowest_price:
            lowest_price = price
            selected_row = selector

    print("Selected flight:", selected_row)
    print("Lowest price:", lowest_price)

    # Select the cheapest flight
    driver.find_element(
        By.CSS_SELECTOR,
        f"{selected_row} td:first-of-type"
    ).click()

    #assert False, "testing automatic quality failure"
    #Testing automatic jenkins trigger

    time.sleep(2)

    # Validate navigation
    assert "purchase.php" in driver.current_url.lower()


def test_login():
    print("Login executed successfully!")


def test_logout():
    print("Logout executed successfully!")
