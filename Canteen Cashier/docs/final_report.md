# Final Project Report

## Project Overview

SynCafe Canteen Cashier is a desktop application for recording canteen orders. It lets a cashier browse menu items, build a cart, calculate discounts, accept cash payments, save orders, display receipts, and review sales for a selected date.

## Implemented Features

- Menu browsing with category filtering and name search.
- Cart management: add one unit, remove one unit, or clear the cart.
- Price calculation for subtotal, combo discounts, order discounts, and final total.
- Cash payment validation and change calculation.
- Order persistence in `data/orders.json`.
- Digital receipt display and saving to a text file.
- Daily sales summary by local calendar date.

## Business Rules

- Menu prices and payments use whole Rupiah.
- One `Main` or `Rice Bowl` item can pair with one `Drink`; each eligible drink receives a 10% discount.
- The least expensive eligible drinks receive combo discounts first.
- Orders with an original subtotal of at least Rp150,000 receive a 5% order discount after combo discounts.
- Payment must cover the final total. Change is the amount paid minus that total.
- Daily reports include order count, items sold, gross sales, discounts, and net sales.

The pricing implementation follows these rules. Percentage values are rounded using Python's built-in `round`; the business rules do not specify a separate rounding policy for fractional Rupiah.

## Application Structure

The project separates responsibilities into:

- **GUI** (`src/gui`): screens and reusable visual components.
- **Models** (`src/models`): menu items, carts, payments, orders, and report data.
- **Services** (`src/services`): pricing, checkout, JSON storage, receipt generation, and reporting.
- **Utilities** (`src/utils`): date/time helpers, money formatting, validation, and shared constants.
- **Data** (`data`): menu catalog and saved orders in JSON format.

This separation keeps display code apart from business calculations and file storage.

## Verification Results

The following command was run from the project directory:

```powershell
python -m unittest discover -s tests -v
```

**Result: 4 tests passed.** The available tests check Rupiah input and formatting, payment change, rejection of insufficient payment, and a basic daily summary.

The automated test coverage is currently narrower than the scenarios listed in `docs/test_plan.md` and `docs/test_report.md`: `tests/test_cart.py`, `tests/test_order.py`, and `tests/test_pricing.py` are empty. Therefore, cart behavior, discount calculation, and checkout persistence are not covered by automated tests at this time. The GUI has not been reported as manually tested in this report.

## Flow Review and Known Gaps

The main transaction path in the application is coherent: select items, review calculated prices, enter sufficient payment, save the order, and display the receipt. The daily summary is a separate page available through navigation; it is not a required step after every receipt. This differs from the sequence shown in `main_flow.mmd`.

The checkout flow diagram also presents the empty-cart message as part of checkout, while the application prevents opening the payment window when the cart is empty.

## Conclusion

The project implements the core cashier workflow and its documented pricing and payment rules. The four available automated tests pass, but additional tests are needed to verify cart operations, discount edge cases, and order persistence comprehensively.