from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from api.users.models import User
# Create your tests here.
class GradeTests(APITestCase):
    def setUp(self):
        self.student =User.objects.create_user(
            username="test_student",
            password="pass123",
            role="student"
        )
        self.client.force_authenticate(user =self.student)

    def test_student_cannot_create_grade(self):
        response = self.client.post("/api/grade/",{})
        self.assertEqual(response.status_code,403)

