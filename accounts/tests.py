from unittest.mock import patch

from django.test import SimpleTestCase


class SignupViewTests(SimpleTestCase):
    def test_signup_page_renders(self):
        response = self.client.get('/accounts/signup/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create Account')
        self.assertNotContains(response, '150 characters or fewer')
        self.assertNotContains(response, 'Your password must contain')
        self.assertNotContains(response, 'Enter the same password as before')

    def test_invalid_signup_rerenders_form(self):
        response = self.client.post('/accounts/signup/', data={})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required.')

    @patch('accounts.views.SignupForm')
    def test_valid_signup_redirects_to_login(self, signup_form):
        signup_form.return_value.is_valid.return_value = True
        response = self.client.post('/accounts/signup/', data={})

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, '/accounts/login/')

    def test_login_page_renders(self):
        response = self.client.get('/accounts/login/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome Back!')

    def test_invalid_login_form_rerenders(self):
        response = self.client.post('/accounts/login/', data={})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required.')

    @patch('accounts.views.authenticate', return_value=None)
    def test_invalid_credentials_show_error(self, authenticate):
        response = self.client.post(
            '/accounts/login/',
            data={'username': 'unknown', 'password': 'wrong-password'},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Invalid username or password.')