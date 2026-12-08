from decimal import Decimal
import re


def test_TC15_add_product(shop):
    shop.add()
    shop.contains('#content', 'MacBook')


def test_TC16_update_quantity(shop):
    shop.add()
    shop.fill('input[name^="quantity"]', '2')
    shop.click('button[data-original-title="Update"], button[title="Update"]')
    shop.contains('.alert-success', 'Success')
    assert shop.find('input[name^="quantity"]').get_attribute('value') == '2'


def test_TC17_remove_product(shop):
    shop.add()
    shop.click('#content form button.btn-danger')
    shop.contains('#content', 'Your shopping cart is empty')


def test_TC18_cart_calculation(shop):
    shop.add()
    shop.fill('input[name^="quantity"]', '2')
    shop.click('button[data-original-title="Update"], button[title="Update"]')
    shop.contains('.alert-success', 'Success')

    def money(text):
        return Decimal(re.sub(r'[^0-9.]', '', text))

    unit = money(shop.text('#content form tbody tr td:nth-last-child(2)'))
    total = money(shop.text('#content form tbody tr td:last-child'))

    assert total == unit * 2