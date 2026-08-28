from types import SimpleNamespace
from unittest import TestCase

from api.controllers import Subtotal


class SubtotalCostTests(TestCase):
  def test_simple_cost(self):
    order = [SimpleNamespace(quantity=5, item=SimpleNamespace(price=1.0)) for _ in range(3)]

    cost = Subtotal.calculate(order)

    self.assertEqual(cost, 15)

  def test_complex_cost(self):
    order = [
      SimpleNamespace(quantity=2, item=SimpleNamespace(price=3.5)),
      SimpleNamespace(quantity=1, item=SimpleNamespace(price=4.5)),
    ]

    cost = Subtotal.calculate(order)

    self.assertEqual(cost, 11.5)
