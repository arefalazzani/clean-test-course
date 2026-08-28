from types import SimpleNamespace
from unittest import TestCase

from api.controllers import Delivery


class DeliveryCostTests(TestCase):
  def test_lots_of_items_at_a_long_distance_uses_highest_fee(self):
    order = [SimpleNamespace(quantity=5) for _ in range(3)]

    cost = Delivery.calculate(order, distance=6)

    self.assertEqual(cost, 7.50)

  def test_medium_order_at_a_medium_distance_uses_middle_fee(self):
    order = [SimpleNamespace(quantity=2) for _ in range(3)]

    cost = Delivery.calculate(order, distance=4)

    self.assertEqual(cost, 5)

  def test_small_order_uses_default_fee(self):
    order = [SimpleNamespace(quantity=1)]

    cost = Delivery.calculate(order, distance=1)

    self.assertEqual(cost, 3.50)
