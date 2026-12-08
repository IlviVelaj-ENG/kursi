from django.test import TestCase
from django.urls import reverse


class RandomApiTests(TestCase):
    def test_random_number_returns_int(self):
        response = self.client.get(reverse("random_number"))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("number", data)
        self.assertIsInstance(data["number"], int)
        self.assertGreaterEqual(data["number"], 1)
        self.assertLessEqual(data["number"], 100)

    def test_random_message_returns_string(self):
        response = self.client.get(reverse("random_message"))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("message", data)
        self.assertIsInstance(data["message"], str)
        self.assertTrue(len(data["message"]) > 0)
