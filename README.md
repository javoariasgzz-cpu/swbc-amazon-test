# Amazon TV Cart — Selenium Test Automation

## What is this?
End-to-end automated test suite for Amazon.com.mx, built as a technical assignment for SWBC/SWIVEL.
The goal was to automate a complete shopping flow — from searching for a product to verifying the price in the cart — using Selenium WebDriver with the Page Object Model pattern, supporting multiple browsers and parallel execution.

## Product Under Test
Amazon.com.mx — TV product search and cart flow.

## Note on Amazon URL
This test suite runs on **amazon.com.mx** (Mexican Amazon) rather than amazon.com.
When accessing amazon.com from a Mexican IP address, Amazon detects the location and
disables the "Add to Cart" button for most products, showing "This item cannot be
shipped to your selected delivery location" instead. To ensure the full shopping flow
works end-to-end including cart functionality, amazon.com.mx was used as it correctly
serves products available for delivery in Mexico.

The test logic, POM structure, parallel execution, and all automation requirements
remain identical regardless of which Amazon domain is used.

## Objective
Automate and validate the following user journey:
1. Launch Amazon.com.mx
2. Search for "TV"
3. Select the third search result and save its price
4. Add the product to the cart
5. Navigate to the cart and confirm the displayed price matches the saved price

## Scope
**Included:**
- Full end-to-end shopping flow automation
- Price capture from search results
- Cart price verification
- Cross-browser support (Chrome and Firefox)
- Parallel test execution across both browsers
- Warranty/protection popup handling
- Robot detection screen handling

**Out of scope:** Checkout flow, payment processing, user authentication, negative scenarios.

## Tech Stack
- Python 3.14
- Selenium WebDriver 4.44
- Pytest 9.0
- pytest-xdist — parallel test execution
- webdriver-manager — automatic ChromeDriver and GeckoDriver management
- Page Object Model (POM)
- WebDriverWait + Expected Conditions (explicit synchronization)

## Project Structure

```
swbc_amazon_test/
├── pages/
│   ├── __init__.py
│   ├── home_page.py           # Amazon homepage — URL, search box, search actions
│   ├── search_results_page.py # Search results — locating and clicking the third result
│   ├── product_page.py        # Product page — Add to Cart, navigate to cart
│   └── cart_page.py           # Cart page — price reading and verification
├── tests/
│   ├── __init__.py
│   └── test_amazon.py         # Main test case — full end-to-end flow
├── conftest.py                # Browser fixture — Chrome and Firefox setup, parallel config
├── pytest.ini                 # Pytest configuration — verbose output, 2 parallel workers
└── README.md
```
## How to Run

**Prerequisites:**
- Python 3.8+
- Google Chrome
- Mozilla Firefox

**Install dependencies:**
```bash
pip install selenium pytest webdriver-manager pytest-xdist
```

**Run both browsers in parallel (default):**
```bash
pytest tests/test_amazon.py -v
```

**Run Chrome only:**
```bash
pytest tests/test_amazon.py -v -k "chrome"
```

**Run Firefox only:**
```bash
pytest tests/test_amazon.py -v -k "firefox"
```

**Expected behavior:**
Both browsers open simultaneously, each executing the full test flow independently. Results are reported per browser. Both browsers close automatically when done.

## Key Decisions

- **Page Object Model from day one** — each page of the flow has its own class with locators and actions fully separated from test logic. If Amazon changes a selector, only the relevant page object needs updating.

- **Parametrized browser fixture** — instead of running a separate command per browser, the `driver` fixture in `conftest.py` is parametrized with `["chrome", "firefox"]`. pytest-xdist runs both in parallel automatically with `-n 2`.

- **webdriver-manager for driver handling** — eliminates the need to manually download or update ChromeDriver or GeckoDriver. The correct driver version is resolved automatically at runtime.

- **JavaScript clicking for cross-browser reliability** — Firefox has stricter requirements for element interactability than Chrome. Using `execute_script("arguments[0].click()")` ensures consistent behavior across both browsers without browser-specific code paths.

- **Explicit waits over implicit** — WebDriverWait with Expected Conditions is used for all dynamic interactions. This prevents flaky failures caused by slow page loads or lazy-rendered elements.

- **DevTools inspection for accurate locators** — when locators failed during development, Chrome DevTools was used to inspect the exact HTML structure and identify the correct selectors. For example, the warranty popup dismiss button was identified as `id="attachSiNoCoverage"` through direct inspection.

- **Price formatting fix** — Amazon.com.mx renders prices with the whole number and decimal fraction in separate HTML elements. The price parser explicitly combines them with a decimal separator to prevent misreads like `581900.0` instead of `5819.00`.

- **Graceful popup handling** — both the warranty/protection upsell popup and Amazon's robot detection screen are handled with `try/except` blocks so they never cause test failures when they appear unexpectedly.

## Results
- 2 automated test cases (Chrome + Firefox) covering the full shopping flow
- Both browsers pass consistently in parallel execution
- Price verification confirmed end-to-end: search results price matches cart price
- Suite runs to completion without manual intervention across both browsers

## What I Would Improve Next
- Add negative test cases (product out of stock, invalid search terms)
- Implement headless browser execution for CI/CD pipeline integration
- Add screenshot capture on test failure for easier debugging
- Expand to additional product categories beyond TVs
- Add retry logic for flaky network-dependent steps