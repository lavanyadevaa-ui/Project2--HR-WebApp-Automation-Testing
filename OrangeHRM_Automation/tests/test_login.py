from pages.login_page import LoginPage
import time

def test_valid_login(driver):

    driver.get(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    )

    login = LoginPage(driver)

    login.login(
        "Admin",
        "admin123"
    )

    time.sleep(5)

    print("Current URL:", driver.current_url)
    print("Page Source:", driver.page_source[:1000])

    assert "dashboard" in driver.current_url.lower()