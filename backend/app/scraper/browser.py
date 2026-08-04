"""
File: browser.py

Purpose:
Extract all farmer schemes using Playwright.
"""

from playwright.sync_api import sync_playwright


class Browser:
    """Browser class for scraping farmer schemes."""

    def extract_all_schemes(self, url: str):

        with sync_playwright() as p:

            # Launch browser
            browser = p.chromium.launch(headless=False)

            page = browser.new_page()

            page.goto(url)

            page.wait_for_load_state("networkidle")

            # Get all tables
            tables = page.locator("table")

            # Playwright table indexes
            scheme_tables = [5, 6, 8, 12, 15, 16, 17, 18, 19]

            all_schemes = []

            # Read each scheme table
            for table_index in scheme_tables:

                table = tables.nth(table_index)

                rows = table.locator("tr")

                scheme = {}

                for row_index in range(rows.count()):

                    row = rows.nth(row_index)

                    columns = row.locator("td")

                    if columns.count() != 3:
                        continue

                    key = columns.nth(0).inner_text().strip()
                    value = columns.nth(2).inner_text().strip()

                    # Remove extra spaces
                    key = " ".join(key.split())
                    value = " ".join(value.split())

                    if key:
                        scheme[key] = value

                if scheme:
                    all_schemes.append(scheme)

            browser.close()

            return all_schemes