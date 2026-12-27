from django.test import TestCase
from customers.models import Customer
from deals.models import Deal, DealStageHistory
from django.contrib.auth import get_user_model
from deals.services import change_deal_stage
from unittest.mock import patch
from deals.forms import DealForm

# Create your tests here.

User = get_user_model()

class ServicesTest(TestCase):

    def test_change_deal_stage(self):
        user = User.objects.create_user(
            username="test_user",
        )

        customer = Customer.objects.create(
            name="Test Company",
        )

        deal = Deal.objects.create(
            customer=customer,
            title="Test Deal",
            amount=100000,
        )

        change_deal_stage(deal, Deal.Stage.WON, user)
        deal.refresh_from_db()
        self.assertEqual(deal.stage, "WON")
        self.assertEqual(
            DealStageHistory.objects.filter(deal=deal).count(),
            1
        )

        history = DealStageHistory.objects.get(deal=deal)
        self.assertEqual(history.old_stage, "NEW")
        self.assertEqual(history.new_stage, "WON")
        self.assertEqual(history.changed_by, user)


    def test_change_deal_stage_to_same_stage(self):
        
        user = User.objects.create_user(
            username="test_user",
        )

        customer = Customer.objects.create(
            name="Test Company",
        )

        deal = Deal.objects.create(
            customer=customer,
            title="Test Deal",
            amount=100000,
        )

        change_deal_stage(deal, Deal.Stage.NEW, user)
        self.assertEqual(
            DealStageHistory.objects.filter(deal=deal).count(),
            0
        )


    def test_change_deal_stage_invalid_value(self):
        
        user = User.objects.create_user(
            username="test_user",
        )

        customer = Customer.objects.create(
            name="Test Company",
        )

        deal = Deal.objects.create(
            customer=customer,
            title="Test Deal",
            amount=100000,
        )

        with self.assertRaises(ValueError):
            change_deal_stage(deal, "INVALID", user)
        
        self.assertEqual(
            DealStageHistory.objects.filter(deal=deal).count(),
            0
        )

        deal.refresh_from_db()
        self.assertEqual(deal.stage, Deal.Stage.NEW)


    def test_transaction_rollback_on_history_error(self):
        
        user = User.objects.create_user(
            username="test_user",
        )

        customer = Customer.objects.create(
            name="Test Company",
        )

        deal = Deal.objects.create(
            customer=customer,
            title="Test Deal",
            amount=100000,
        )

        with patch(
            "deals.services.DealStageHistory.objects.create",
            side_effect=Exception("Database error"),
        ):
            with self.assertRaises(Exception):
                change_deal_stage(deal, "WON", user)
        deal.refresh_from_db()
        self.assertEqual(deal.stage, "NEW")


    def test_deal_form_valid(self):
        
        user = User.objects.create_user(
            username="test_user",
        )

        customer = Customer.objects.create(
            name="Test Company",
        )

        form = DealForm(data={
            "customer": customer.id,
            "manager": user.id,
            "title": "Test Deal",
            "amount": 100000,
        })

        self.assertTrue(form.is_valid())


    def test_deal_form_invalid_zero_amount(self):
        user = User.objects.create_user(
            username="test_user",
        )

        customer = Customer.objects.create(
            name="Test Company",
        )

        form = DealForm(data={
            "customer": customer.id,
            "manager": user.id,
            "title": "Test Deal",
            "amount": 0,
        })
        self.assertFalse(form.is_valid())


    def test_deal_form_invalid_negative_amount(self):
        user = User.objects.create_user(
            username="test_user",
        )

        customer = Customer.objects.create(
            name="Test Company",
        )

        form = DealForm(data={
            "customer": customer.id,
            "manager": user.id,
            "title": "Test Deal",
            "amount": -100,
        })
        self.assertFalse(form.is_valid())