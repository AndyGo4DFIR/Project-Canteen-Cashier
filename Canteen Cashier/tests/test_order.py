#Coder : Andy
import tempfile
import unittest
from src.models import Cart, MenuItem
from src.services import OrderService, PricingService, StorageService
class OrderTests(unittest.TestCase):
    def test_checkout_saves_order_and_clears_cart(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            storage = StorageService(directory)
            orders = OrderService(storage, PricingService())
            cart = Cart()
            cart.add(MenuItem("rice", "Rice Bowl", "Rice Bowl", 35000))
            order = orders.checkout(cart, 50000)
            self.assertEqual(order.total, 35000)
            self.assertEqual(order.change, 15000)
            self.assertTrue(cart.is_empty)
            self.assertEqual(len(storage.load_orders()), 1)
    def test_insufficient_payment_does_not_clear_cart(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            orders = OrderService(StorageService(directory), PricingService())
            cart = Cart()
            cart.add(MenuItem("rice", "Rice Bowl", "Rice Bowl", 35000))
            with self.assertRaisesRegex(ValueError, "at least equal"):
                orders.checkout(cart, 10000)
            self.assertFalse(cart.is_empty)
            self.assertEqual(orders.orders, [])
if __name__ == "__main__":
    unittest.main()