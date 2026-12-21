import unittest

from app import create_database, insecure_authenticate, secure_authenticate


class SqlInjectionLabTests(unittest.TestCase):
    def setUp(self):
        self.connection = create_database()

    def tearDown(self):
        self.connection.close()

    def test_valid_credentials_work_in_both_versions(self):
        self.assertEqual(
            insecure_authenticate(self.connection, "alice", "demo-pass"),
            ("alice",),
        )
        self.assertEqual(
            secure_authenticate(self.connection, "alice", "demo-pass"),
            ("alice",),
        )

    def test_insecure_query_can_be_manipulated(self):
        # Demonstração isolada: comentário SQL neutraliza a verificação seguinte.
        result = insecure_authenticate(
            self.connection, "alice' --", "not-the-password"
        )
        self.assertEqual(result, ("alice",))

    def test_parameterized_query_treats_input_as_data(self):
        result = secure_authenticate(
            self.connection, "alice' --", "not-the-password"
        )
        self.assertIsNone(result)

    def test_unknown_user_is_rejected(self):
        self.assertIsNone(
            secure_authenticate(self.connection, "mallory", "anything")
        )


if __name__ == "__main__":
    unittest.main()
