#Coder : Andy
import unittest
from src.models import Cart, MenuItem
class CartTests(unittest.TestCase):
    def setUp(self) -> None:
        self.item = MenuItem("rice", "Chicken Rice Bowl", "Rice Bowl", 35000)
        self.cart = Cart()
    def test_add_and_remove_updates_quantity_and_subtotal(self) -> None:
        self.cart.add(self.item)
        self.cart.add(self.item)
        self.assertEqual(self.cart.quantity_of("rice"), 2)
        self.assertEqual(self.cart.subtotal, 70000)
        self.cart.remove_one("rice")
        self.assertEqual(self.cart.subtotal, 35000)
        self.cart.remove_one("rice")
        self.assertTrue(self.cart.is_empty)
    def test_remove_missing_item_raises_error(self) -> None:
        with self.assertRaises(KeyError):
            self.cart.remove_one("missing")
if __name__ == "__main__":
    unittest.main()