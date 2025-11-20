from django.contrib import admin
from .models import TestingDatabase,Course,Enrollment,Payment,Schedule,Invoice

# Register your models here.
admin.site.register(TestingDatabase)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Payment)
admin.site.register(Schedule)
admin.site.register(Invoice)
