from django.db import models
from products.models import Products
from users.models import Users

class Orders(models.Model):
    order_status = models.CharField(
        max_length=25,
        default="ordered",
        verbose_name="Order Status",
        help_text="The status of the order."
    )

    user = models.ForeignKey(
        Users,
        on_delete=models.CASCADE, 
        related_name="orders",    
        verbose_name="User",
        help_text="The user associated with the order.",
        null=False, 
        blank=False 
    )

    product = models.ForeignKey(
        Products,
        on_delete=models.CASCADE, 
        related_name="orders",    
        verbose_name="Product",
        help_text="The product associated with the order.",
        null=False, 
        blank=False 
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
        help_text="The date and time when the order was created."
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Updated At",
        help_text="The date and time when the order was last updated."
    )

    class Meta:
        verbose_name = "Order"
        verbose_name_plural = "Orders"
        ordering = ['-created_at']

    def __str__(self):
        return f"Order #{self.id} by {self.user.username} for {self.product.name}"
