# Test Report

Run the unit tests from the project directory:

```powershell or cmd
python -m unittest discover -s tests -v
```

The automated tests cover cart behavior, discount calculation, payment validation, order persistence, and daily summary calculations.

Suggested manual demonstration:

1. Open the Menu screen and add a main item and a drink.
2. Open the Cart and review the combo discount and total.
3. Enter cash on the Payment screen and check the change.
4. Save the digital receipt.
5. Open Daily Summary and review today's sales.
