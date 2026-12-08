def test_TC11_existing_product(shop):
    shop.search('MacBook')
    shop.contains('.product-thumb', 'MacBook')

def test_TC12_missing_product(shop):
    shop.search('zznonexistent987654')
    shop.contains('#content', 'There is no product')

def test_TC13_empty_search(shop):
    shop.search('')
    shop.contains('#content h1', 'Search')
    assert shop.find('#input-search').get_attribute('value') == ''

def test_TC14_product_details(shop):
    shop.product()
    assert shop.find('#button-cart').is_enabled()
    assert shop.text('#content h1')
