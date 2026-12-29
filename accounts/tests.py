from django.test import TestCase
from django.urls import reverse

from .models import User


class CustomerRegistrationTests(TestCase):

    def setUp(self):
        self.register_url = reverse("register")

        self.valid_data = {
            "username": "newcustomer",
            "email": "customer@example.com",
            "password1": "StrongTestPassword123!",
            "password2": "StrongTestPassword123!",
        }

    def test_registration_page_loads(self):
        response = self.client.get(self.register_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/register.html")

    def test_customer_can_register(self):
        response = self.client.post(self.register_url, self.valid_data)

        self.assertRedirects(response, reverse("login"))

        user = User.objects.get(username="newcustomer")

        self.assertEqual(user.role, User.Role.CUSTOMER)
        self.assertEqual(user.email, "customer@example.com")

    def test_password_is_hashed(self):
        self.client.post(self.register_url, self.valid_data)

        user = User.objects.get(username="newcustomer")

        self.assertNotEqual(user.password, self.valid_data["password1"])

        self.assertTrue(user.check_password(self.valid_data["password1"]))

    def test_cannot_register_as_agent(self):
        data = {
            **self.valid_data,
            "role": User.Role.AGENT,
        }

        self.client.post(self.register_url, data)

        user = User.objects.get(username="newcustomer")

        self.assertEqual(user.role, User.Role.CUSTOMER)

    def test_duplicate_username_is_rejected(self):
        User.objects.create_user(
            username="newcustomer", password="ExistingPassword123!"
        )

        response = self.client.post(self.register_url, self.valid_data)

        self.assertEqual(response.status_code, 200)

        self.assertEqual(User.objects.filter(username="newcustomer").count(), 1)

    def test_mismatched_passwords_are_rejected(self):
        data = {
            **self.valid_data,
            "password2": "DifferentPassword123!",
        }

        response = self.client.post(self.register_url, data)

        self.assertEqual(response.status_code, 200)

        self.assertFalse(User.objects.filter(username="newcustomer").exists())

    def test_email_is_required(self):
        data = {
            **self.valid_data,
            "email": "",
        }

        response = self.client.post(self.register_url, data)

        self.assertEqual(response.status_code, 200)

        self.assertFalse(User.objects.filter(username="newcustomer").exists())

    def test_authenticated_customer_cannot_register(self):
        user = User.objects.create_user(
            username="existingcustomer", password="ExistingPassword123!"
        )

        self.client.force_login(user)

        response = self.client.get(self.register_url)

        self.assertRedirects(response, reverse("tickets"))

    def test_authenticated_agent_cannot_register(self):
        agent = User.objects.create_user(
            username="supportagent",
            password="AgentPassword123!",
            role=User.Role.AGENT,
        )

        self.client.force_login(agent)

        response = self.client.get(self.register_url)

        self.assertRedirects(response, reverse("agent_queue"))
