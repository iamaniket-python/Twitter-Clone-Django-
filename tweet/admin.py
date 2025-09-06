from django.contrib import admin
from .models import Tweet
# Register your models here.

@admin.register(Tweet)
class tweetadmin(admin.ModelAdmin):
    list_display=("User","text","image","created_at","updated_at")