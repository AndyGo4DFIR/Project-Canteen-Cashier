# Business Rules

## Menu and Cart

- Menu prices are whole-rupiah integers.
- Adding a menu item adds one unit to the cart.
- Removing a selected item removes one unit. A cart line disappears when its quantity reaches zero.
- Subtotal is the sum of each item's price multiplied by its quantity.
- Checkout is not allowed when the cart is empty.

## Discounts

- One item in the `Main` or `Rice Bowl` category can pair with one item in the `Drink` category.
- Each eligible pair receives a 10% discount on the drink.
- The least expensive eligible drinks receive the combo discounts first.
- A cart with a subtotal of at least Rp150,000 receives a 5% order discount after combo discounts.

## Payment

- Payment uses whole Rupiah.
- Cash received must be at least the final total.
- Change equals cash received minus the final total.

## Daily Summary

- Orders are grouped by their local calendar date.
- Gross sales are the sum of order subtotals.
- Discounts include both combo and order discounts.
- Net sales are the sum of final paid totals.
