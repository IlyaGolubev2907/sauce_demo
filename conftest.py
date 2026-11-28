
import allure
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        dest="browser",
        default="chrome",
        choices=["chrome", "firefox"]
    )

    parser.addoption(
        "--headless",
        action="store_true",
        dest="headless",
        default=False
    )


@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("browser", default="chrome")
    headless = request.config.getoption("headless", default=False)

    with allure.step("Инициализация драйвера"):
        if browser_name == "chrome":
            options = Options()

            if headless:
                options.add_argument("--headless=new")

            chrome_prefs = {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
            }
            options.add_experimental_option("prefs", chrome_prefs)

            options.add_argument("--incognito")
            options.add_argument("--disable-notifications")
            options.add_argument("--disable-popup-blocking")
            options.add_argument("--disable-infobars")

            if not headless:
                options.add_argument("--start-maximized")

            driver = webdriver.Chrome(options=options)

        elif browser_name == "firefox":
            options = webdriver.FirefoxOptions()

            if headless:
                options.add_argument("--headless")

            driver = webdriver.Firefox(options=options)

        driver.implicitly_wait(10)

    try:
        yield driver
    finally:
        driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browser")

        if driver:
            try:
                screenshot = driver.get_screenshot_as_png()

                allure.attach(
                    screenshot,
                    name="Screenshot on failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as error:
                print(f"Не удалось сделать скриншот: {error}")
