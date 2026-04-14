from django.contrib import admin
from .models import CustomUser, Article
from django.contrib.auth.admin import UserAdmin

class CustomUserAdmin(UserAdmin):
    # Тізімде көрінетін бағандар
    list_display = ('username', 'email', 'is_staff', 'is_active')
    # Профильде өзгертуге болатын өрістер
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('profile_picture', 'bio')}),
    )
    # Жаңа қолданушы қосқандағы өрістер
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('profile_picture', 'bio')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Article)
