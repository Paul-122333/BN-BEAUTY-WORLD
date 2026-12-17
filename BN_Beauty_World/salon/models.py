from django.db import models
from django.utils import timezone


class CarouselSlide(models.Model):
    title = models.CharField(max_length=150, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="carousel/")
    button_text = models.CharField(max_length=50, blank=True)
    button_url = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Homepage carousel slide"
        verbose_name_plural = "Homepage carousel slides"

    def __str__(self):
        return self.title or f"Carousel slide {self.pk}"


class ServiceStyle(models.Model):
    class Category(models.TextChoices):
        MEN = "men", "Men's haircuts"
        WOMEN = "women", "Women's hairstyles"
        BRIDAL = "bridal", "Bridal services"
        NAILS = "nails", "Fingernail designs"

    name = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=Category.choices)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="services/", blank=True, null=True)
    price = models.DecimalField(max_digits=12, decimal_places=0, default=0)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["category", "display_order", "name"]

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    service = models.ForeignKey(
        ServiceStyle, on_delete=models.SET_NULL,
        null=True, blank=True, related_name="appointments"
    )
    requested_date = models.DateField()
    requested_time = models.TimeField()
    message = models.TextField(blank=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["requested_date", "requested_time", "-created_at"]

    def __str__(self):
        return f"{self.customer_name} — {self.requested_date}"
