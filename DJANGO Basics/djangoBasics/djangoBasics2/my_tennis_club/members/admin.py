from django.contrib import admin
from.models import Member

class Memberadmin(admin.ModelAdmin):
    list_display = ("FirstName", "LastName")
# Register your models here.
admin.site.register(Member,Memberadmin)