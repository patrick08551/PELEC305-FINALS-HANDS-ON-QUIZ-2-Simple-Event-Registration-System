# your_app_name/admin.py
from django.contrib import admin
from .models import EventRegistration

@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    # Fields displayed in the admin list view
    list_display = ('full_name', 'email', 'age')
    
    # Adds a search bar at the top
    search_fields = ('full_name', 'email')
    
    # Adds sidebar filters for quick filtering
    list_filter = ('age',)
    
    # Orders entries by newest first
    ordering = ('-pk',)
    
    # Optional: Hide the password field from the admin form
    # exclude = ('password',)