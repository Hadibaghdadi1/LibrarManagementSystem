import unittest


def authenticate_user(email, password, staff_data):

    for user in staff_data:
        if user["Email"] == email and user["Password"] == password:
            if user["Status"].lower() == "active":
                return user
            elif user["Status"].lower() == "blocked":
                return None
            elif user["Status"].lower() == "inactive":
                return None
    return None


def caesar_decrypt(text, shift):
    decrypted = ""
    shift_alpha = "abcdefghijklmnopqrstuvwxyz "

    i = 0
    while i < len(text):
        char = text[i]
        if char in ['!', ',']:
            decrypted += char
        elif char.lower() in shift_alpha:
            position = shift_alpha.find(char.lower())
            new_position = (position - shift) % len(shift_alpha)
            new_char = shift_alpha[new_position]
            if char.isupper():
                decrypted += new_char.upper()
            else:
                decrypted += new_char
        else:
            decrypted += char
        i += 1

    return decrypted


class TestLibrarySystem(unittest.TestCase):

    def setUp(self):

        self.staff_data = [
            {
                "UserID": "301",
                "Name": "Alice Johnson",
                "Role": "Supervisor",
                "Email": "alice.johnson@example.com",
                "PhoneNumber": "555-2001",
                "HireDate": "15/06/2018",
                "Password": "ali01",
                "Status": "active"
            },
            {
                "UserID": "302",
                "Name": "Robert Smith",
                "Role": "Librarian",
                "Email": "robert.smith@example.com",
                "PhoneNumber": "555-2002",
                "HireDate": "21/09/2020",
                "Password": "rob02",
                "Status": "blocked"
            },
            {
                "UserID": "304",
                "Name": "Daniel Green",
                "Role": "Librarian",
                "Email": "daniel.green@example.com",
                "PhoneNumber": "555-2004",
                "HireDate": "11/04/2021",
                "Password": "dan04",
                "Status": "active"
            }
        ]

    def test_authenticate_user_valid(self):
        user = authenticate_user("alice.johnson@example.com", "ali01", self.staff_data)
        self.assertIsNotNone(user)
        self.assertEqual(user["Name"], "Alice Johnson")
        self.assertEqual(user["Role"], "Supervisor")

    def test_authenticate_user_blocked(self):
        user = authenticate_user("robert.smith@example.com", "rob02", self.staff_data)
        self.assertIsNone(user)

    def test_authenticate_user_invalid(self):

        user = authenticate_user("alice.johnson@example.com", "wrong_password", self.staff_data)
        self.assertIsNone(user)


class TestCaesarCipher(unittest.TestCase):

    def test_caesar_decrypt_basic(self):
        encrypted = "czqdglbp"
        decrypted = caesar_decrypt(encrypted, 11)
        self.assertEqual(decrypted, "software")

    def test_caesar_decrypt_with_space(self):
        encrypted = "czqdglbpkopfpwz xpyd"
        decrypted = caesar_decrypt(encrypted, 11)
        self.assertEqual(decrypted, "software development")

    def test_caesar_decrypt_special_chars(self):
        encrypted = "czqdglbp!"  
        decrypted = caesar_decrypt(encrypted, 11)
        self.assertEqual(decrypted, "software!")


if __name__ == "__main__":
    unittest.main()