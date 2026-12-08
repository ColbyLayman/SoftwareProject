# End-to-End Software Testing of OpenCart

**Author:** Colby Layman  
**University:** East Carolina University  
**Course:** Software Testing  
**Date:** December 8, 2026

## 1. Introduction and Motivation

The purpose of this project was to design and implement an automated end-to-end testing suite for OpenCart, an open-source e-commerce application. OpenCart was selected because it contains several important business functions, including customer registration, authentication, product searching, shopping cart management, and checkout.

The primary objective was to evaluate the reliability of these functions through automated software testing techniques, identify defects, and measure application code coverage.

## 2. System Under Test

The system under test was OpenCart version 3.0.3.8. The application was deployed locally using Docker containers, allowing testing to be performed in a controlled environment without affecting a production website.

The following technologies were used:

- OpenCart 3.0.3.8
- PHP 8.1
- MySQL 5.7
- Docker and Docker Compose
- Python 3.11
- Selenium WebDriver
- pytest
- pytest-html
- pytest-cov
- Xdebug
- Visual Studio Code

The testing scope focused on customer-facing storefront functionality.

## 3. Testing Methodology

Several software testing techniques were implemented throughout the project.

### Functional Testing

Functional testing was used to verify that individual application features behaved according to their expected requirements.

### Boundary Value Analysis

Boundary value analysis was applied to customer registration by testing password length requirements, including passwords below and at the minimum accepted length.

### Equivalence Partitioning

Equivalence partitioning was used to evaluate valid and invalid inputs, including email addresses, login credentials, and product search queries.

### Regression Testing

Regression testing was performed after corrective changes to ensure that previously working functionality remained operational.

### End-to-End Testing

End-to-end testing evaluated the complete customer journey, beginning with account registration and ending with successful order placement using Bank Transfer in a local testing environment.

## 4. Test Suite Design

The automated test suite was developed using Python, Selenium WebDriver, and pytest. Tests were separated into individual modules based on application functionality.

A reusable page helper class was implemented to reduce code duplication and provide common operations such as navigation, element selection, form completion, registration, authentication, and product searching.

Explicit waits and AJAX synchronization were implemented to improve test reliability.

### Test Cases

| Test ID | Description | Final Result |
|---|---|---|
| TC01 | Valid customer registration | Pass |
| TC02 | Invalid email registration | Pass |
| TC03 | Duplicate email registration | Pass |
| TC04 | Empty required registration fields | Pass |
| TC05 | Password below minimum length | Pass |
| TC06 | Minimum password length | Pass |
| TC07 | Valid customer login | Pass |
| TC08 | Incorrect password | Pass |
| TC09 | Empty login credentials | Pass |
| TC10 | Customer logout | Pass |
| TC11 | Search for an existing product | Pass |
| TC12 | Search for a nonexistent product | Pass |
| TC13 | Empty product search | Pass |
| TC14 | Product details verification | Pass |
| TC15 | Add product to shopping cart | Pass |
| TC16 | Update shopping cart quantity | Pass |
| TC17 | Remove product from shopping cart | Pass |
| TC18 | Shopping cart total calculation | Pass |
| TC19 | Checkout page verification | Pass |
| TC20 | Complete customer journey and order placement | Pass |

## 5. End-to-End Customer Journey

The complete customer journey was implemented in TC20. This test automated the following sequence:

1. Register a new customer account.
2. Log out of the customer account.
3. Log back in using valid credentials.
4. Search for a MacBook.
5. Add the product to the shopping cart.
6. Navigate to checkout.
7. Enter billing information.
8. Select Bank Transfer as the payment method.
9. Accept the Terms and Conditions.
10. Confirm the order.
11. Verify successful order placement.

The test successfully verified the order confirmation message, demonstrating that the selected customer purchasing workflow operated correctly.

No real financial transaction was performed.

## 6. Testing Results

The final regression testing execution successfully completed all 20 automated test cases.

| Metric | Result |
|---|---:|
| Total test cases | 20 |
| Passed | 20 |
| Failed | 0 |
| Pass rate | 100% |

The final test results were exported into an HTML report using pytest-html.

## 7. Code Coverage Analysis

Two separate coverage measurements were collected to evaluate the application and automated testing framework.

### 7.1 PHP Application Coverage

Xdebug was used to collect PHP execution coverage during automated testing. A custom Python analysis script combined coverage records and generated an HTML report.

| Metric | Initial Coverage Run | Final Coverage Run |
|---|---:|---:|
| HTTP coverage records | 124 | 258 |
| Observed PHP files | 75 | 87 |
| Executable lines | 3,157 | 3,850 |
| Executed lines | 1,971 | 2,796 |
| Missed lines | 1,186 | 1,054 |
| Observed line coverage | 62.43% | 72.62% |

The completion of the end-to-end checkout workflow increased observed PHP coverage by 10.19 percentage points.

### 7.2 Coverage of Important Application Functionality

| Application Component | Line Coverage |
|---|---:|
| Order confirmation | 100% |
| Payment method | 100% |
| Order processing model | 100% |
| Checkout success | 100% |
| Bank Transfer controller | 100% |
| Customer logout | 100% |
| Product catalog model | 100% |
| Customer registration | 82.72% |
| Shopping cart | 80.99% |
| Product search | 78.41% |
| Checkout controller | 75.86% |
| Billing address | 69.32% |
| Customer login | 62.00% |
| Product details | 37.89% |

The results demonstrate strong coverage of several important e-commerce functions, particularly order processing, payment selection, registration, and shopping cart management.

### 7.3 Python Automation Coverage

The Python testing framework was evaluated using pytest-cov.

| Metric | Result |
|---|---:|
| Total statements | 223 |
| Executed statements | 203 |
| Missed statements | 20 |
| Statement coverage | 91% |
| Branch coverage | 55% |
| Combined coverage | 88% |

The remaining uncovered Python code primarily consists of alternative checkout paths and exception-handling logic that were not required during successful test execution.

Python coverage measures the automated testing framework rather than the OpenCart application itself.

## 8. Defect Analysis

Four issues were documented during the testing process.

| Defect ID | Description | Severity | Priority |
|---|---|---|---|
| BUG-001 | PHP warnings corrupting AJAX responses | High | High |
| BUG-002 | Storage relocation causing HTTP 500 errors | High | High |
| BUG-003 | Incorrect cart removal selector | Medium | Medium |
| BUG-004 | Checkout synchronization failure | High | High |

The first issue involved application compatibility with the selected PHP environment. The second involved storage configuration within Docker. The remaining two issues were defects in the automated testing framework.

Corrective changes included modifying PHP error handling, restoring storage directory configuration, improving CSS selectors, and implementing explicit AJAX synchronization.

Following these changes, all 20 automated test cases passed regression testing.

Detailed reproduction steps, expected results, actual results, severity, priority, and resolutions are included in the separate bug report.

## 9. Challenges and Lessons Learned

One of the largest challenges was configuring OpenCart within Docker and resolving compatibility issues between OpenCart and PHP 8.1.

Another significant challenge involved synchronizing Selenium with dynamically loaded checkout components. Manual testing helped determine that the checkout functionality was operational and that improvements were needed within the automated testing framework.

This project demonstrated the importance of reusable testing components, explicit waits, regression testing, defect classification, and measuring coverage of the actual application rather than relying exclusively on test pass rates.

## 10. Limitations and Future Improvements

The reported PHP coverage represents observed storefront PHP files. Unloaded files, language files, view files, and dead code were excluded. Therefore, the reported 72.62% does not represent coverage of the entire OpenCart codebase.

The application error handler was modified to prevent PHP warnings from corrupting responses. This mitigated the compatibility issue but did not eliminate the underlying warnings.

Future testing could include:

- Additional shipping workflows.
- Coupon and discount validation.
- Product reviews.
- Alternative payment methods.
- Guest checkout.
- Administration functionality.
- Additional negative checkout scenarios.

These improvements could increase application coverage and evaluate