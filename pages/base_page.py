from uuid import uuid4
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

class Shop:
    """Page helpers targeting the default OpenCart 3.x storefront."""
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url.rstrip('/') + '/'
        self.wait = WebDriverWait(driver, 12)

    def go(self, route):
        self.driver.get(self.url + 'index.php?route=' + route)

    def find(self, css):
        return self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, css)))

    def click(self, css):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, css))).click()

    def fill(self, css, value):
        field = self.find(css)
        field.clear()
        field.send_keys(value)

    def text(self, css):
        return self.find(css).text

    def contains(self, css, text):
        self.wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, css), text))

    def register(self, email=None, password='TestPass123!', first='Test', last='Student'):
        email = email or f'test-{uuid4().hex[:12]}@example.com'
        self.go('account/register')
        for field, value in [('firstname',first),('lastname',last),('email',email),('telephone','9195550100'),('password',password),('confirm',password)]:
            self.fill('#input-' + field, value)
        self.click('input[name="agree"]')
        self.click('input[type="submit"]')
        return email

    def logout(self):
        self.go('account/logout')

    def login(self, email, password):
        self.go('account/login')
        self.fill('#input-email', email)
        self.fill('#input-password', password)
        self.click('input[type="submit"]')

    def search(self, query):
        self.go('common/home')
        field = self.find('#search input')
        field.clear()
        field.send_keys(query, Keys.ENTER)
        self.contains('#content h1', 'Search')

    def product(self):
        self.search('MacBook')
        self.click('.product-thumb h4 a')
        self.contains('#content h1', 'MacBook')

    def add(self):
        self.product()
        self.click('#button-cart')
        self.contains('.alert-success', 'Success')
        self.go('checkout/cart')
