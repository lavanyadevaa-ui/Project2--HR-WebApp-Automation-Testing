from datetime import datetime


def take_screenshot(driver, test_name):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    path = f"screenshots/{test_name}_{timestamp}.png"

    driver.save_screenshot(path)

    return path