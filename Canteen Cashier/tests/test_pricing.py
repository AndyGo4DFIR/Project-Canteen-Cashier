#Coder : Andy
import unittest
from src.models import Cart, MenuItem
from src.services import PricingService
class PricingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.pricing = PricingService()
    def test_combo_discount_applies_to_one_drink_per_main(self) -> None:
        cart = Cart()
        cart.add(MenuItem("meal", "Pasta", "Main", 40000))
        cart.add(MenuItem("drink", "Coffee", "Drink", 20000))
        quote = self.pricing.calculate(cart)
        self.assertEqual(quote.combo_discount, 2000)
        self.assertEqual(quote.total, 58000)
    def test_order_discount_applies_above_threshold(self) -> None:
        cart = Cart()
        cart.add(MenuItem("meal", "Steak", "Main", 55000))
        cart.add(MenuItem("meal-2", "Pasta", "Main", 50000))
        cart.add(MenuItem("drink", "Coffee", "Drink", 50000))
        quote = self.pricing.calculate(cart)
        self.assertEqual(quote.combo_discount, 5000)
        self.assertEqual(quote.order_discount, 7500)
        self.assertEqual(quote.total, 142500)
if __name__ == "__main__":
    unittest.main()