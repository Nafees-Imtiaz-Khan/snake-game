from django.contrib import admin

# Register your models here.
from .models import Advertisement

@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('title', 'discount', 'status')
    list_filter = ('status',)
