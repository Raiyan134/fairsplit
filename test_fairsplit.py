import unittest

from fairsplit import split_cents, to_cents


class Promises(unittest.TestCase):
    def test_promises_hold_for_many_bills(self):
        for total in range(0, 2001):
            for people in range(1, 51):
                shares = split_cents(total, people)
                self.assertEqual(len(shares), people)
                self.assertEqual(sum(shares), total)
                self.assertLessEqual(max(shares) - min(shares), 1)
                self.assertGreaterEqual(min(shares), 0)

    def test_bad_input_is_rejected(self):
        for total, people in [(-1, 2), (100, 0), (100, -3)]:
            with self.assertRaises(ValueError):
                split_cents(total, people)
        for text in ["abc", "1.005", "NaN", "Infinity"]:
            with self.assertRaises(ValueError):
                to_cents(text)

    def test_money_text(self):
        self.assertEqual(to_cents("100.50"), 10050)
        self.assertEqual(to_cents("0.29"), 29)


if __name__ == "__main__":
    unittest.main()
