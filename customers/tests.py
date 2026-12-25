from django.test import TestCase
from customers.models import Customer
from deals.models import Deal
# Create your tests here.

class CustomerListTest(TestCase):

    def test_customer_list_returns_200(self):
        Customer.objects.create(
            name="Test Company",
            email="test@example.com",
            phone="+77001234567",
        )
        response = self.client.get("/customers/")
        self.assertContains(response, "Список клиентов")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Company")


class CustomerCreateTest(TestCase):
    def test_create_customer(self):
        response = self.client.post("/customers/create/", {
            "name": "New Company",
            "email": "new@example.com",
            "phone": "+77009999999",
        })
        exists = Customer.objects.filter(name="New Company").exists()
        self.assertTrue(exists)
        self.assertRedirects(response, "/customers/create/")

    def test_create_customer_with_invalid_email(self):

        response = self.client.post("/customers/create/",{
            "name": "Invalid Company",
            "email": "not-an-email",
            "phone": "+77001234567",
        })

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        exists = Customer.objects.filter(name="Invalid Company").exists()
        self.assertFalse(exists)

class CustomerUpdateTest(TestCase):
    def test_update_customer(self):
        customer = Customer.objects.create(
            name="Old Company",
            email="old@example.com",
            phone="+77001111111",
        )
        response = self.client.post(
            f"/customers/{customer.id}/update/",
            {
                "name": "Updated Company",
                "email": "updated@example.com",
                "phone": "+77002222222",
            }
        )
        customer.refresh_from_db()
        self.assertEqual(customer.name, "Updated Company")
        self.assertEqual(customer.email, "updated@example.com")
        self.assertEqual(customer.phone, "+77002222222")
        self.assertRedirects(response, "/customers/")

    def test_update_customer_with_invalid_email(self):
        customer = Customer.objects.create(
            name="It company",
            email="it@example.com",
            phone="+7 787 888 77 88"
        )
        response = self.client.post(
            f"/customers/{customer.id}/update/",
            {
                "name": "Updated Company",
                "email": "invalid-email",
                "phone": "+ 7 878 777 88 77",
            }
        )
        self.assertEqual(response.status_code, 200)
        customer.refresh_from_db()
        self.assertEqual(customer.name, "It company")
        self.assertEqual(customer.email, "it@example.com")
        self.assertEqual(customer.phone, "+7 787 888 77 88")
        self.assertTrue(response.context["form"].errors)


class CustomerDeleteTest(TestCase):
    def test_delete_customer(self):
        customer = Customer.objects.create(
            name="Small company",
            email = "small@example.com",
            phone = "+77777777777"
        )
        response = self.client.post(f"/customers/{customer.id}/delete/")
        exists = Customer.objects.filter(id=customer.id).exists()
        self.assertFalse(exists)
        self.assertRedirects(response, "/customers/")


class CustomerProtectedDeleteTest(TestCase):
    def test_cannot_delete_customer_with_deals(self):

        customer = Customer.objects.create(
            name="Protected Company",
            email="protected_company@example.com",
            phone="+7 123 888 99 99",
        )

        Deal.objects.create(
            customer=customer,
            title="CRM Implementation",
            amount=1500000,
        )

        response = self.client.post(
            f"/customers/{customer.id}/delete/",
            follow=True,
        )

        self.assertContains(
            response,
            "Невозможно удалить клиента: у него есть связанные сделки."
        )
        exists = Deal.objects.filter(customer=customer).exists()
        self.assertTrue(Customer.objects.filter(id=customer.id).exists())
        self.assertTrue(exists)