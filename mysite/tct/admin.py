from django.contrib import admin
from tct.courses.models import Course
from tct.teacher.models import Teacher
from tct.student.models import Student

admin.site.register(Course)
admin.site.register(Teacher)
admin.site.register(Student)


