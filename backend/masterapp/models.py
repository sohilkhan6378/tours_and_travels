"""Dynamic CMS-first models for travel platform."""
from django.contrib.auth.models import User
from django.db import models


class TimeStampedModel(models.Model):
    """Reusable timestamp base model."""

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SiteSettings(TimeStampedModel):
    site_name = models.CharField(max_length=120)
    logo_url = models.URLField(blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=30, blank=True)
    address = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.site_name


class Menu(TimeStampedModel):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    page = models.ForeignKey('Page', related_name='menus', on_delete=models.SET_NULL, null=True, blank=True)
    external_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self) -> str:
        return self.title


class Page(TimeStampedModel):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    meta_title = models.CharField(max_length=255, blank=True)
    meta_description = models.TextField(blank=True)
    is_published = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.title


class Section(TimeStampedModel):
    page = models.ForeignKey(Page, related_name='sections', on_delete=models.CASCADE, null=True, blank=True)
    key = models.CharField(max_length=120)
    heading = models.CharField(max_length=255)
    sub_heading = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)
    is_enabled = models.BooleanField(default=True)
    payload = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self) -> str:
        return self.key


class Banner(TimeStampedModel):
    title = models.CharField(max_length=180)
    image_url = models.URLField()
    cta_label = models.CharField(max_length=80, blank=True)
    cta_target = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']


class Destination(TimeStampedModel):
    name = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    country = models.CharField(max_length=120)
    state = models.CharField(max_length=120, blank=True)
    summary = models.TextField(blank=True)
    hero_image = models.URLField(blank=True)
    gallery = models.JSONField(default=list, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class TourPackage(TimeStampedModel):
    destination = models.ForeignKey(Destination, related_name='packages', on_delete=models.CASCADE)
    name = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    duration_days = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    discount_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    inclusions = models.JSONField(default=list, blank=True)
    exclusions = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Itinerary(TimeStampedModel):
    package = models.ForeignKey(TourPackage, related_name='itineraries', on_delete=models.CASCADE)
    day_number = models.PositiveIntegerField()
    title = models.CharField(max_length=180)
    details = models.TextField(blank=True)

    class Meta:
        ordering = ['day_number', 'id']
        unique_together = ('package', 'day_number')


class UserProfile(TimeStampedModel):
    user = models.OneToOneField(User, related_name='profile', on_delete=models.CASCADE)
    phone = models.CharField(max_length=30, blank=True)
    city = models.CharField(max_length=120, blank=True)


class Booking(TimeStampedModel):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        CANCELLED = 'cancelled', 'Cancelled'

    user = models.ForeignKey(User, related_name='bookings', on_delete=models.CASCADE)
    package = models.ForeignKey(TourPackage, related_name='bookings', on_delete=models.CASCADE)
    travel_date = models.DateField()
    travelers = models.PositiveIntegerField(default=1)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)


class Payment(TimeStampedModel):
    booking = models.OneToOneField(Booking, related_name='payment', on_delete=models.CASCADE)
    gateway = models.CharField(max_length=60)
    transaction_id = models.CharField(max_length=120, unique=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=30)
    metadata = models.JSONField(default=dict, blank=True)


class Review(TimeStampedModel):
    user = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    package = models.ForeignKey(TourPackage, related_name='reviews', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField(blank=True)
    is_approved = models.BooleanField(default=False)
