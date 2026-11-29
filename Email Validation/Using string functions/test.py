import unittest

from email_validator import validate_email


class TestValidEmails(unittest.TestCase):
    def test_valid_emails(self):
        valid = [
            "palak_dev@gmail.com",
            "john.doe@example.co.in",
            "name+tag@gmail.com",
            "user@my-site.com",
            "1palak@gmail.com",
            "a@b.co",
            "  palak@gmail.com  ",
        ]
        for email in valid:
            with self.subTest(email=email):
                is_valid, message = validate_email(email)
                self.assertTrue(is_valid, f"{email!r} should be valid, got: {message}")


class TestInvalidEmails(unittest.TestCase):
    def test_invalid_emails(self):
        invalid = [
            "",
            "   ",
            "ab@c",
            "palakgmail.com",
            "palak@@gmail.com",
            "@gmail.com",
            "palak@",
            "palak@gmailcom",
            "palak@.com",
            "palak@gmail.com.",
            "palak@gmail..com",
            "pa..lak@gmail.com",
            "palak.@gmail.com",
            ".palak@gmail.com",
            "_palak@gmail.com",
            "palak dev@gmail.com",
            "palak#1@gmail.com",
            "palak@-gmail.com",
            "palak@gmail-.com",
            "palak@gmail.c",
            "palak@gmail.c0m",
            "palak@gm_ail.com",
            "élan@example.com",
            "a" * 65 + "@gmail.com",
        ]
        for email in invalid:
            with self.subTest(email=email):
                is_valid, _ = validate_email(email)
                self.assertFalse(is_valid, f"{email!r} should be invalid")

    def test_error_messages(self):
        cases = {
            "ab@c": "too short",
            "palakgmail.com": "exactly one '@'",
            "palak@gmailcom": "must contain a dot",
            "palak@gmail..com": "consecutive dots",
            "palak dev@gmail.com": "spaces",
            "palak#1@gmail.com": "invalid character '#'",
            "palak@gmail.c": "at least 2 letters",
        }
        for email, expected in cases.items():
            with self.subTest(email=email):
                _, message = validate_email(email)
                self.assertIn(expected, message)


if __name__ == "__main__":
    unittest.main()