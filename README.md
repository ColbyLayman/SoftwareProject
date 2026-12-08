# OpenCart automated testing
Target: default English OpenCart 3.x storefront with sample catalog, USD, account registration enabled and privacy agreement configured. Use a disposable local installation, not a live store. Install OpenCart 3.x from its official release and follow its installation wizard with PHP and MySQL. Set the storefront URL below to the actual installation. Select a release and record its exact version in the report.

Windows PowerShell:
```
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:OPENCART_URL = 'http://localhost/opencart/'
.venv\Scripts\python.exe -m pytest --html=reports/test_results.html --self-contained-html
.venv\Scripts\python.exe -m pytest --cov=pages --cov-report=html:reports/coverage --cov-report=term-missing
```
Install Chrome. Selenium Manager may need internet to obtain ChromeDriver. Tests create disposable accounts. No real payments or orders are submitted. TC20 covers the journey through checkout entry only; extend it to confirm an order using a local test payment method if full purchase coverage is required. Selectors and expected messages must be verified against your installed version. No browser execution was performed when creating this starter.

Python coverage measures automation helper code, NOT OpenCart PHP. For actual application code coverage use PHP Xdebug coverage mode with a request-level collector in the local test environment, aggregate executed executable lines across Selenium requests, and report the covered/total executable lines for relevant PHP modules. The functionality matrix is supplementary, not a substitute. Never report fabricated results or classify automation/environment failures as product bugs without reproduction.
