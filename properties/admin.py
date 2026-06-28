from django.contrib import admin
from .models import Agency, Property


@admin.register(Agency)
class AgencyAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'country', 'year_founded', 'website')
    search_fields = ('name', 'city', 'country')
    list_filter = ('country',)


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'property_type', 'status', 'city', 'price', 'agency')
    list_filter = ('property_type', 'status', 'city', 'agency')
    search_fields = ('title', 'city', 'location')
    list_editable = ('status',)
    fieldsets = (
        ('Basic Info', {
            'fields': ('agency', 'title', 'image', 'property_type', 'status', 'price')
        }),
        ('Location', {
            'fields': ('location', 'city')
        }),
        ('Details', {
            'fields': ('area', 'rooms', 'floor', 'year_built')
        }),
    )
