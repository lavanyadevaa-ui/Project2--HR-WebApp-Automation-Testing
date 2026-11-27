from selenium.webdriver.common.by import By


class DashboardPage:

    ADMIN = (By.XPATH, "//span[text()='Admin']")
    PIM = (By.XPATH, "//span[text()='PIM']")
    LEAVE = (By.XPATH, "//span[text()='Leave']")
    TIME = (By.XPATH, "//span[text()='Time']")

    def __init__(self, driver):
        self.driver = driver

    def verify_menu(self):

        assert self.driver.find_element(
            *self.ADMIN
        ).is_displayed()

        assert self.driver.find_element(
            *self.PIM
        ).is_displayed()

        assert self.driver.find_element(
            *self.LEAVE
        ).is_displayed()