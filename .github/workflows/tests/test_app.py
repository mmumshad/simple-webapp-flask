
import unittest
from app import app


class FlaskAppTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_route(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.decode(), "Welcome!")

    def test_how_are_you_route(self):
        response = self.client.get("/how-are-you")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data.decode(),
            "I am good, how about you?"
        )


if __name__ == "__main__":
    unittest.main()
