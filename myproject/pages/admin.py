from django.contrib import admin
from .models import ContactSubmission
from .Bookmodel import BookModel
admin.site.register(BookModel)
admin.site.register(ContactSubmission)

# Register your models here.
