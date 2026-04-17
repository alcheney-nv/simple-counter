import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="module")
def driver():
    """Set up headless Chrome for testing."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.get("http://localhost:5173")

    # Wait for the app to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".display"))
    )

    yield driver
    driver.quit()


def get_counter_value(driver):
    """Get the current counter value from the display."""
    display = driver.find_element(By.CSS_SELECTOR, ".display")
    return int(display.get_attribute("value"))


def click_plus(driver, times=1):
    """Click the plus button N times."""
    btn = driver.find_element(By.CSS_SELECTOR, ".btn-plus")
    for _ in range(times):
        btn.click()


def click_minus(driver, times=1):
    """Click the minus button N times."""
    btn = driver.find_element(By.CSS_SELECTOR, ".btn-minus")
    for _ in range(times):
        btn.click()


class TestCounter:
    """Test the counter app functionality."""

    def test_initial_value_is_zero(self, driver):
        """Counter should start at 0."""
        assert get_counter_value(driver) == 0

    def test_plus_five_times_shows_five(self, driver):
        """Clicking + five times should show 5."""
        click_plus(driver, 5)
        assert get_counter_value(driver) == 5

    def test_minus_two_times_shows_three(self, driver):
        """After showing 5, clicking - twice should show 3."""
        click_minus(driver, 2)
        assert get_counter_value(driver) == 3

    def test_minus_below_zero(self, driver):
        """Counter should be able to go negative."""
        click_minus(driver, 5)  # 3 - 5 = -2
        assert get_counter_value(driver) == -2

    def test_back_to_zero(self, driver):
        """Clicking + twice from -2 should show 0."""
        click_plus(driver, 2)
        assert get_counter_value(driver) == 0
