from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    page.goto('http://localhost:5000/student')
    page.wait_for_timeout(2000)
    page.screenshot(path='/home/jules/verification/screenshots/student.png')

    page.goto('http://localhost:5000/admin')
    page.wait_for_timeout(2000)
    page.screenshot(path='/home/jules/verification/screenshots/admin.png')

    page.goto('http://localhost:5000/driver')
    page.wait_for_timeout(2000)
    page.screenshot(path='/home/jules/verification/screenshots/driver.png')

    browser.close()
