from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from events.models import Category, Event


class ManageEventStatusTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        user_model = get_user_model()
        cls.admin = user_model.objects.create_user(
            username='admin',
            email='admin@example.com',
            password='test-password',
            role='admin',
        )
        cls.organizer = user_model.objects.create_user(
            username='organizer',
            email='organizer@example.com',
            password='test-password',
            role='organizer',
        )
        category = Category.objects.create(name='Music')
        cls.event = Event.objects.create(
            organizer=cls.organizer,
            category=category,
            name='Live show',
            description='A live music event',
            date=timezone.now(),
            location='City Hall',
            price='25.00',
            total_seats=100,
            available_seats=100,
        )

    def setUp(self):
        self.client.force_login(self.admin)

    def test_manage_events_shows_status_summary_and_actions(self):
        response = self.client.get(reverse('manage_events'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Pending review')
        self.assertContains(response, 'Approve')
        self.assertContains(response, 'Reject')
        self.assertContains(response, 'css/manage_events.css')

    def test_admin_can_update_event_status(self):
        for status in ('approved', 'rejected'):
            with self.subTest(status=status):
                response = self.client.post(
                    reverse('update_event_status', args=[self.event.id]),
                    {'status': status},
                )

                self.assertRedirects(response, reverse('manage_events'))
                self.event.refresh_from_db()
                self.assertEqual(self.event.status, status)
