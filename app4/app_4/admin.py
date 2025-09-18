from django.contrib import admin
from .models import student


@admin.register(student)
class StudnetAdmin(admin.ModelAdmin):
    list_display=['name','age','fname']
