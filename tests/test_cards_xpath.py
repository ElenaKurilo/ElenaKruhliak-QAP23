import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


def test_cards_visible_xpath(driver):
    driver.get("http://localhost:3000/")

    cards_link = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/automation-lab/cards']"))
    )
    cards_link.click()

    btn = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@class='trigger-btn']"))
    )
    btn.click()

    cards_block = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//div[@class='cards-grid']"))
    )

    cards = driver.find_elements(By.XPATH, "//div[@class='cards-grid']//div[contains(@class, 'card')]")

    print(f"\nНайдено карточек: {len(cards)}\n")

    assert cards_block.is_displayed()
    assert len(cards) > 0
