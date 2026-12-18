from django.contrib.auth import get_user_model
from django.test import Client, TestCase

from .models import Wish


class WishAccessTests(TestCase):
    def setUp(self):
        self.owner = get_user_model().objects.create_user('owner')
        self.wish = Wish.objects.create(user=self.owner, text='Original')
        self.client.force_login(self.owner)
        self.edit = f'/edit/{self.wish.pk}/'
        self.delete = f'/delete/{self.wish.pk}/'

    def test_owner_can_edit_and_delete(self):
        self.assertEqual(self.client.post(self.edit, {'wish_text': 'New'}).status_code, 302)
        self.wish.refresh_from_db()
        self.assertEqual(self.wish.text, 'New')
        self.assertEqual(self.client.post(self.delete).status_code, 302)
        self.assertFalse(Wish.objects.exists())

    def test_other_user_cannot_read_or_change_wish(self):
        self.client.force_login(get_user_model().objects.create_user('other'))
        self.assertNotContains(self.client.get('/'), 'Original')
        for path in (self.edit, self.delete):
            self.assertEqual(self.client.post(path, {'wish_text': 'New'}).status_code, 404)
        self.wish.refresh_from_db()
        self.assertEqual(self.wish.text, 'Original')

    def test_get_is_read_only(self):
        for path in (self.edit, self.delete):
            self.assertEqual(self.client.get(path).status_code, 405)

    def test_csrf_required(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        for path in (self.edit, self.delete):
            self.assertEqual(client.post(path).status_code, 403)

    def test_invalid_edit_query(self):
        self.assertEqual(self.client.get('/?edit=bad').status_code, 200)


class ProductionSettingsTests(TestCase):
    def test_requires_secret_and_secure_cookies(self):
        import os
        import runpy
        from wishlist_project import settings
        from unittest.mock import patch
        from django.core.exceptions import ImproperlyConfigured

        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ImproperlyConfigured):
                runpy.run_path(settings.__file__)
            os.environ['DJANGO_SECRET_KEY'] = 'test-only'
            config = runpy.run_path(settings.__file__)
            self.assertFalse(config['DEBUG'])
            self.assertTrue(config['SESSION_COOKIE_SECURE'])
            self.assertTrue(config['CSRF_COOKIE_SECURE'])
