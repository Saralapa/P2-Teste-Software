from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


def before_all(context):
    service = Service(ChromeDriverManager().install())
    context.browser = webdriver.Chrome(service=service)
    context.browser.maximize_window()
    context.browser.implicitly_wait(10)


def after_all(context):
    context.browser.quit()
