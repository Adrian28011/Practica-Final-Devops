import unittest
from app import app


class TestHolaMundo(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_responde_200(self):
        respuesta = self.client.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_mensaje(self):
        respuesta = self.client.get("/")
        self.assertIn("Hola Mundo", respuesta.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()