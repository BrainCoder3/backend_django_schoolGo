from api.professor.models import Professor
from api.student.models import Student
from api.classroom.models import Classroom
from api.subject.models import Subject
from api.course.models import Course
from api.grade.models import Grade
from rest_framework.test import APITestCase
from api.users.models import User
class GradeTests(APITestCase):
    def setUp(self):
        self.student_user = User.objects.create_user(username="test_student", password="pass123", role="student")
        self.prof_user = User.objects.create_user(username="test_prof", password="pass123", role="professor")

        self.professor = Professor.objects.create(user=self.prof_user, employee_number="T001", hire_date="2024-01-01", specialty="Maths", phone="0600000000")
        self.classroom = Classroom.objects.create(name="6A", level="6", academic_year="2025-2026", main_professor=self.professor)
        self.student = Student.objects.create(user=self.student_user, classroom=self.classroom, student_number="E001", date_of_birth="2011-01-01", enrollment_date="2025-09-01", parent_name="X", parent_phone="0600000001", address="rue X")
        self.subject = Subject.objects.create(name="Maths")
        self.course = Course.objects.create(subject=self.subject, professor=self.professor, academic_year="2025-2026")

    def test_student_cannot_create_grade(self):
        self.client.force_authenticate(user=self.student_user)
        response = self.client.post("/api/grade/", {})
        self.assertEqual(response.status_code, 403)

    def test_professor_can_create_grade(self):
        self.client.force_authenticate(user=self.prof_user)
        data = {"student": self.student.id, "course": self.course.id, "value": 15.5, "term": "T1", "date": "2026-01-15"}
        response = self.client.post("/api/grade/", data)
        self.assertEqual(response.status_code, 201)

    def test_filter_grade_by_term(self):
        self.client.force_authenticate(user=self.prof_user)
        Grade.objects.create(student=self.student, course=self.course, value=10, term="T1", date="2026-01-15")
        Grade.objects.create(student=self.student, course=self.course, value=15, term="T2", date="2026-02-15")

        response = self.client.get("/api/grade/?term=T1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"]), 1)