from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User 

# Register our cusyom user model with django

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # colums displayed in the user management table
    list_display = (
        'username',
        'first_name',
        'last_name',
        'email',
        'role',
        'is_active',
        'is_staff',

    )

    # allow adinistrators to filter users
    list_filter = (
        'role',
        'is_active',
        'is_staff',
        'is_superuser',
    )

    # allow administrators to search for users
    search_fields = (
        'username',
        'first_name',
        'last_name',
        'email',
    )

    # arrange users alphabetically 
    ordering = ('username',)

     # Display business role when editing an existing user
    fieldsets = UserAdmin.fieldsets + (
        ("CementFlow Business Role", {
            "fields": ("role",),
        }),
    )

    # Display business role when creating a new user
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("CementFlow Business Role", {
            "fields": ("role",),
        }),
    )

    # Customize the administration panel branding
admin.site.site_header = "CementFlow Administration"
admin.site.site_title = "CementFlow Admin"
admin.site.index_title = "System Administration"

# Register your models here.
