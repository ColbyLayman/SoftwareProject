def test_TC07_valid_login(shop):
    email = shop.register()
    shop.logout()
    shop.login(email, 'TestPass123!')
    shop.contains('#content', 'My Account')

def test_TC08_wrong_password(shop):
    email = shop.register()
    shop.logout()
    shop.login(email, 'wrong-password')
    shop.contains('.alert-danger', 'Warning')

def test_TC09_empty_login(shop):
    shop.login('', '')
    shop.contains('.alert-danger', 'Warning')

def test_TC10_logout(shop):
    shop.register()
    shop.logout()
    shop.contains('#content h1', 'Account Logout')
