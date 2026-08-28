from unittest import TestCase

from api.controllers import Tax


class TaxTests(TestCase):
  def test_tax_includes_default_delivery_fee(self):
    subtotal = 15
    default_delivery_fee = 3.50

    tax = Tax.calculate(subtotal, default_delivery_fee)

    self.assertEqual(tax, 1.53)
