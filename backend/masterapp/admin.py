"""Admin power center configuration with advanced list controls."""
from django.contrib import admin

from .models import (
    Banner,
    Booking,
    Destination,
    Itinerary,
    Menu,
    Page,
    Payment,
    Review,
    Section,
    SiteSettings,
    TourPackage,
    UserProfile,
)


class SectionInline(admin.TabularInline):
    model = Section
    extra = 1


class ItineraryInline(admin.TabularInline):
    model = Itinerary
    extra = 1


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'contact_email', 'contact_phone', 'updated_at')
    search_fields = ('site_name', 'contact_email')


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'order', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'updated_at')
    list_filter = ('is_published',)
    search_fields = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [SectionInline]


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('key', 'heading', 'page', 'order', 'is_enabled')
    list_filter = ('is_enabled', 'page')
    search_fields = ('key', 'heading')


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('title',)


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'state', 'is_featured', 'is_active')
    list_filter = ('is_featured', 'is_active', 'country')
    search_fields = ('name', 'country', 'state')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'destination', 'duration_days', 'price', 'is_active')
    list_filter = ('is_active', 'destination')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ItineraryInline]


@admin.register(Itinerary)
class ItineraryAdmin(admin.ModelAdmin):
    list_display = ('package', 'day_number', 'title')
    search_fields = ('title',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'package', 'travel_date', 'travelers', 'status')
    list_filter = ('status', 'travel_date')
    search_fields = ('user__username', 'package__name')


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('booking', 'gateway', 'transaction_id', 'amount', 'status')
    list_filter = ('gateway', 'status')
    search_fields = ('transaction_id',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'package', 'rating', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'rating')
    search_fields = ('user__username', 'package__name')


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'city', 'updated_at')
    search_fields = ('user__username', 'phone', 'city')


# Custom admin branding for Indian-inspired premium design.
admin.site.site_header = 'Shyam Sarkar Tours & Travels Admin'
admin.site.site_title = 'SSTT Admin'
admin.site.index_title = 'Dynamic Platform Control Center'
