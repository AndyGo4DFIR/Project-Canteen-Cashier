# Test Plan

The project uses the standard-library `unittest` framework.

| Area | Scenarios |
|---|---|
| Cart | Add items, remove one unit, update subtotal, reject missing item |
| Pricing | Combo discount per eligible pair, 5% threshold discount |
| Payment | Calculate change, reject insufficient payment, parse Rupiah input |
| Checkout | Save a successful order, clear the cart, preserve the cart after failed payment |
| Summary | Calculate order count, sold quantity, gross sales, and net sales for a date |

Run all tests from the project directory:

```powershell
python -m unittest discover -s tests -v
```
