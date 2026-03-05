from abc import ABC

from rest_framework.exceptions import ValidationError
from tct.courses.models import Course
from tct.student.models import Student


class AbstractEnrollment(ABC):

    @staticmethod
    def enroll_student(course_id, student_ids):
        raise NotImplementedError

    @staticmethod
    def unenroll_student(course_id, student_ids):
        raise NotImplementedError

class Enrollment(ABC):

    @staticmethod
    def enroll_student(course_id, student_id):
        student = Student.objects.get(id = student_id)
        course = Course.objects.get(id = course_id)

        if course.status != "active":
            raise ValidationError("Can not enroll in inactive course")
        if course.student.count() >= course.number_of_students:
            raise ValidationError("Course capacity is reacher")

        enrollment, created = Enrollment.objects.get_or_create(
            student = student,
            course = course,
        )
