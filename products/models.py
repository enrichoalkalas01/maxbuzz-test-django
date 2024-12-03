from django.db import models

class Products(models.Model):
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="Product Name",
        help_text="The name of the product."
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Product Price",
        help_text="The price of the product in currency."
    )

    stock = models.PositiveIntegerField(
        verbose_name="Stock Quantity",
        help_text="The available stock for the product."
    )

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Product Description",
        help_text="A brief description of the product."
    )

    is_active = models.BooleanField(
        default=True,
        blank=True,
        verbose_name="Is Active",
        help_text="Set to false if the product is no longer available."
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
        verbose_name = "Product"
        verbose_name_plural = "Products"
        ordering = ['-created_at']  # Orders products by newest first

    def __str__(self):
        return f"{self.name} - ${self.price}"
