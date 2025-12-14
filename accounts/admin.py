from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    fieldsets = UserAdmin.fieldsets + (
        ("Additional Info",{
            "fields":("phone","age","profile_picture","address","role")
        },),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Additional_Info",{
                "classes":("wide",),
                "fields":(
                    "phone",
                    "age",
                    "profile_picture",
                    "address",
                    "role",
                )
            },
        ),
    )

admin.site.register(CustomUser,CustomUserAdmin)