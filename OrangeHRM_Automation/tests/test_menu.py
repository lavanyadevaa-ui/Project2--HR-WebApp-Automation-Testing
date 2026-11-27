from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def test_main_menu(driver):

    driver.get(
        "https://opensource-demo.orangehrmlive.com"
    )

    LoginPage(driver).login(
        "Admin",
        "admin123"
    )

    DashboardPage(driver).verify_menu()