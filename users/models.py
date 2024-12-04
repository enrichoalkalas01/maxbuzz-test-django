from django.db import models

class Users(models.Model):
    username = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="username",
        help_text="The name of the username."
    )

    password = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="password",
        help_text="The name of the password."
    )

    email = models.CharField(
        max_length=255,
        blank=True,
        unique=True,
        verbose_name="email",
        help_text="The name of the email."
    )

    phonenumber = models.CharField(
        max_length=255,
        blank=True,
        unique=False,
        verbose_name="phonenumber",
        help_text="The name of the phonenumber."
    )

    type_user = models.CharField(
        max_length=20,
        unique=False,
        default="user",
        verbose_name="type_user",
        help_text="The name of the type_user."
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
        help_text="The date and time when the product was created."
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Updated At",
        help_text="The date and time when the product was last updated."
    )

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
        ordering = ['-created_at']
