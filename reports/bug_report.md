# OpenCart Software Testing – Bug Report

**Author:** Colby Layman  
**Application:** OpenCart 3.0.3.8  
**Date:** December 8, 2026  
**Testing Tools:** Python, Selenium WebDriver, pytest, Docker, Xdebug  
**Environment:** Windows, PHP 8.1, MySQL 5.7

## 1. Defect Summary

| Defect ID | Description | Severity | Priority | Status |
|---|---|---|---|---|
| BUG-001 | PHP warnings corrupt AJAX responses | High | High | Mitigated |
| BUG-002 | Storage relocation causes HTTP 500 errors | High | High | Resolved locally |
| BUG-003 | Incorrect cart removal button selector | Medium | Medium | Resolved |
| BUG-004 | Checkout synchronization failure | High | High | Resolved |

## 2. Detailed Bug Reports

### BUG-001: PHP Warnings Corrupt AJAX Responses

- **Category:** Application compatibility
- **Severity:** High
- **Priority:** High
- **Affected Functionality:** Shopping cart and AJAX operations

**Steps to Reproduce:**

1. Launch OpenCart using PHP 8.1.
2. Navigate to the storefront.
3. Search for a MacBook.
4. Select the product.
5. Click Add to Cart.

**Expected Result:**  
The product is successfully added to the shopping cart, and the server returns a valid JSON response.

**Actual Result:**  
PHP warnings and deprecation messages are included in the server response, resulting in a JSON parsing error that interrupts automated testing.

**Resolution:**  
The application error handler and PHP error-reporting configuration were modified to prevent warning messages from appearing in HTTP responses while retaining error logging.

**Status:** Mitigated. The affected functionality passed regression testing, although the underlying PHP compatibility warnings were not eliminated.

### BUG-002: Storage Relocation Causes HTTP 500 Errors

- **Category:** Application environment and configuration
- **Severity:** High
- **Priority:** High
- **Affected Functionality:** Administration dashboard

**Steps to Reproduce:**

1. Log into the OpenCart administration dashboard.
2. Select the automatic storage relocation option.
3. Navigate to the Extensions page.

**Expected Result:**  
The storage directory is successfully relocated, and administration pages remain accessible.

**Actual Result:**  
OpenCart references a storage directory that does not exist in the Docker environment, resulting in HTTP 500 errors.

**Resolution:**  
The storefront and administration configuration files were updated to reference the original storage directory. The Docker container was restarted, restoring access to the administration dashboard.

**Status:** Resolved in the local testing environment. This workaround is not recommended as a production security configuration.

### BUG-003: Incorrect Cart Removal Button Selector

- **Category:** Test automation defect
- **Severity:** Medium
- **Priority:** Medium
- **Affected Test Case:** TC17

**Steps to Reproduce:**

1. Execute the shopping cart removal test.
2. Add a MacBook to the shopping cart.
3. Attempt to locate and click the removal button.

**Expected Result:**  
Selenium locates the removal button, removes the product, and verifies that the shopping cart is empty.

**Actual Result:**  
Selenium fails to locate the removal button using the original CSS selector, resulting in a timeout.

**Resolution:**  
The CSS selector was updated to target the correct removal button within the shopping cart form.

**Status:** Resolved. TC17 passed subsequent regression testing.

### BUG-004: Checkout Synchronization Failure

- **Category:** Test automation defect
- **Severity:** High
- **Priority:** High
- **Affected Test Case:** TC20

**Steps to Reproduce:**

1. Execute the complete customer journey test.
2. Register and log into a customer account.
3. Add a MacBook to the shopping cart.
4. Enter billing information.
5. Select Bank Transfer and accept the Terms and Conditions.
6. Continue to order confirmation.

**Expected Result:**  
The order confirmation button becomes available, allowing the customer to successfully place an order.

**Actual Result:**  
The automated checkout returns to the billing information section, preventing Selenium from locating the order confirmation button.

**Resolution:**  
Manual checkout was performed successfully to isolate the issue. Explicit AJAX synchronization, improved element selectors, and additional validation were implemented in the automated checkout test.

**Status:** Resolved. TC20 successfully completed order placement during individual and full-suite regression testing.

## 3. Final Regression Testing Results

Following the implementation of the corrective changes, all 20 automated test cases were executed successfully.

| Metric | Final Result |
|---|---:|
| Total Test Cases | 20 |
| Passed | 20 |
| Failed | 0 |
| Test Pass Rate | 100% |
| Observed PHP Line Coverage | 72.62% |
| Python Combined Coverage | 88% |
| Python Statement Coverage | 91% |
| Python Branch Coverage | 55% |

## 4. Conclusion

The testing process identified application compatibility issues, environment configuration problems, and test automation defects. Corrective changes improved the reliability of the testing environment and automated test suite.

The final regression testing demonstrated successful execution of all 20 test cases, including a complete customer journey from account registration through successful order placement using a simulated payment method.

The reported PHP coverage applies to observed storefront files and does not represent coverage of the entire OpenCart codebase. Additional testing of shipping, coupons, product reviews, and alternative payment methods could further improve application coverage.