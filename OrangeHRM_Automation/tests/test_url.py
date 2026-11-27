def test_home_url(driver):

    driver.get(
        "https://opensource-demo.orangehrmlive.com"
    )

    assert "orangehrm" in driver.title.lower()