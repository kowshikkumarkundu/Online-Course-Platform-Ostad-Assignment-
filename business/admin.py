from django.contrib import admin
from business import models

admin.site.register(models.Instructor)
admin.site.register(models.Course)
admin.site.register(models.Student)
admin.site.register(models.Enrollment)
admin.site.register(models.Review)
