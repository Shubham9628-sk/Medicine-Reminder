from django.contrib import admin
from .models import Medicine, Profile, Reminder

# Register your models here.
admin.site.register(Medicine)
admin.site.register(Reminder)
admin.site.register(Profile)
