import unittest
import json


class CloudOpsTests(unittest.TestCase):

    def test_product_json_structure(self):
        product = {
            "id": 1,
            "name": "Cloud VM",
            "price": "1200.00"
        }

        result = json.loads(json.dumps(product))

        self.assertEqual(result["id"], 1)
        self.assertEqual(result["name"], "Cloud VM")
        self.assertEqual(result["price"], "1200.00")

    def test_product_price_is_positive(self):
        price = 1200.00
        self.assertGreater(price, 0)

    def test_product_has_required_fields(self):
        product = {
            "id": 1,
            "name": "Cloud VM",
            "price": 1200.00
        }

        self.assertTrue(
            all(key in product for key in ["id", "name", "price"])
        )


if __name__ == "__main__":
    unittest.main()
