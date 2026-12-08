def test_TC01_valid_registration(shop):
    shop.register()
    shop.contains('#content h1', 'Your Account Has Been Created')

def test_TC02_invalid_email(shop):
    shop.register(email='invalid-email')
    assert 'account/success' not in shop.driver.current_url
    field = shop.find('#input-email')
    assert not shop.driver.execute_script('return arguments[0].validity.valid', field) or 'E-Mail' in shop.text('.text-danger')

def test_TC03_duplicate_email(shop):
    email = shop.register()
    shop.contains('#content h1', 'Your Account Has Been Created')
    shop.logout()
    shop.register(email=email)
    shop.contains('.alert-danger', 'already registered')

def test_TC04_empty_required(shop):
    shop.register(first='', last='')
    shop.contains('.text-danger', 'First Name')

def test_TC05_short_password(shop):
    shop.register(password='abc')
    shop.contains('.text-danger', 'Password')

def test_TC06_minimum_password(shop):
    shop.register(password='Ab12')
    shop.contains('#content h1', 'Your Account Has Been Created')
