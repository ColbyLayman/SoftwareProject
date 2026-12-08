from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    StaleElementReferenceException,
    NoSuchElementException
)


def wait_for_ajax(shop):
    """Wait for OpenCart AJAX requests to finish."""

    shop.wait.until(
        lambda driver: driver.execute_script(
            "return typeof jQuery !== 'undefined' "
            "&& jQuery.active === 0"
        )
    )


def select_option(shop, element_id, option_text):
    """Select an option while handling dynamic dropdown updates."""

    def attempt(driver):
        try:
            element = driver.find_element(By.ID, element_id)

            if not element.is_displayed() or not element.is_enabled():
                return False

            dropdown = Select(element)

            for option in dropdown.options:
                if option.text.strip() == option_text:
                    if not option.is_enabled():
                        return False

                    if not option.is_selected():
                        option.click()

                    return option.is_selected()

            return False

        except (StaleElementReferenceException, NoSuchElementException):
            return False

    shop.wait.until(
        attempt,
        message=f'Unable to select {option_text} in {element_id}'
    )


def test_TC19_checkout_entry(shop):
    shop.add()
    shop.go('checkout/checkout')
    shop.contains('#content h1', 'Checkout')
    assert shop.find('#accordion').is_displayed()


def test_TC20_customer_journey(shop):
    try:
        # Register customer
        email = shop.register()
        shop.contains(
            '#content h1',
            'Your Account Has Been Created'
        )

        # Verify login
        shop.logout()
        shop.login(email, 'TestPass123!')
        shop.contains('#content', 'My Account')

        # Add product
        shop.add()
        shop.contains('#content', 'MacBook')

        # Proceed to checkout
        shop.go('checkout/checkout')
        shop.contains('#content h1', 'Checkout')

        wait_for_ajax(shop)

        # Enter billing address
        shop.fill('#input-payment-firstname', 'Test')
        shop.fill('#input-payment-lastname', 'Student')
        shop.fill('#input-payment-address-1', '123 Test Street')
        shop.fill('#input-payment-city', 'Raleigh')
        shop.fill('#input-payment-postcode', '27601')

        # Select country
        select_option(
            shop,
            'input-payment-country',
            'United States'
        )

        wait_for_ajax(shop)

        # Select state
        select_option(
            shop,
            'input-payment-zone',
            'North Carolina'
        )

        wait_for_ajax(shop)

        # Submit billing address
        shop.click('#button-payment-address')

        wait_for_ajax(shop)

        # Wait for the next available checkout step
        shop.wait.until(
            EC.any_of(
                EC.element_to_be_clickable(
                    (By.ID, 'button-shipping-address')
                ),
                EC.element_to_be_clickable(
                    (By.ID, 'button-shipping-method')
                ),
                EC.element_to_be_clickable(
                    (By.ID, 'button-payment-method')
                )
            )
        )

        # Shipping address, if required
        buttons = shop.driver.find_elements(
            By.ID, 'button-shipping-address'
        )

        if any(b.is_displayed() and b.is_enabled()
               for b in buttons):

            shop.click('#button-shipping-address')
            wait_for_ajax(shop)

        # Shipping method, if required
        shop.wait.until(
            EC.any_of(
                EC.element_to_be_clickable(
                    (By.ID, 'button-shipping-method')
                ),
                EC.element_to_be_clickable(
                    (By.ID, 'button-payment-method')
                )
            )
        )

        buttons = shop.driver.find_elements(
            By.ID, 'button-shipping-method'
        )

        if any(b.is_displayed() and b.is_enabled()
               for b in buttons):

            shipping = shop.find(
                'input[value="flat.flat"]'
            )

            if not shipping.is_selected():
                shipping.click()

            shop.click('#button-shipping-method')
            wait_for_ajax(shop)

        # Wait for payment section
        shop.find('#collapse-payment-method')
        wait_for_ajax(shop)

        # Select Bank Transfer
        payment = shop.find(
            '#collapse-payment-method input[value="bank_transfer"]'
        )

        if not payment.is_selected():
            payment.click()

        # Accept terms and conditions
        terms = shop.find(
            '#collapse-payment-method input[name="agree"]'
        )

        if not terms.is_selected():
            terms.click()

        # Wait for pending AJAX requests
        wait_for_ajax(shop)

        # Verify payment selection
        assert shop.find(
            '#collapse-payment-method input[value="bank_transfer"]'
        ).is_selected()

        # Verify terms are accepted
        assert shop.find(
            '#collapse-payment-method input[name="agree"]'
        ).is_selected()

        # Submit payment method
        shop.click('#button-payment-method')

        wait_for_ajax(shop)

        # Wait for order confirmation section
        shop.find('#collapse-checkout-confirm')

        # Confirm order
        shop.click('#button-confirm')

        # Verify successful order placement
        shop.contains(
            '#content h1',
            'Your order has been placed!'
        )

        assert 'checkout/success' in shop.driver.current_url

        # Save successful checkout evidence
        shop.driver.save_screenshot(
            'reports/TC20_success.png'
        )

    except Exception:
        # Save failure evidence
        shop.driver.save_screenshot(
            'reports/TC20_failure.png'
        )

        print('\nCHECKOUT PAGE CONTENT:')
        print(shop.driver.find_element(By.TAG_NAME, 'body').text)

        print('\nCURRENT URL:')
        print(shop.driver.current_url)

        raise