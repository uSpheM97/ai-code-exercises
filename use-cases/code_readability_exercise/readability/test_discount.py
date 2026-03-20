import unittest
from discount import discount

class TestDiscount(unittest.TestCase):

    def test_percent_discount(self):
        cart = [{'price': 100, 'quantity': 2}]
        promos = [{'type': 'percent', 'value': 10, 'min_purchase': None}]
        user = {'status': 'regular', 'months': 0}

        result = discount(cart, promos, user)
        self.assertEqual(result['discount'], 20)

    def test_vip_discount(self):
        cart = [{'price': 200, 'quantity': 1}]
        promos = []
        user = {'status': 'vip', 'months': 0}

        result = discount(cart, promos, user)
        self.assertEqual(result['discount'], 10)

    def test_free_shipping(self):
        cart = [{'price': 100, 'quantity': 1}]
        promos = [{'type': 'shipping', 'min_purchase': 50}]
        user = {'status': 'regular', 'months': 0}

        result = discount(cart, promos, user)
        self.assertTrue(result['free_shipping'])

if __name__ == '__main__':
    unittest.main()