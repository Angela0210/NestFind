from django.db import models


class Agency(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    year_founded = models.PositiveIntegerField()
    website = models.URLField(blank=True)

    class Meta:
        verbose_name_plural = "Agencies"
        ordering = ['name']

    def __str__(self):
        return self.name


class Property(models.Model):
    TYPE_CHOICES = [
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('studio', 'Studio'),
        ('villa', 'Villa'),
        ('office', 'Office'),
        ('land', 'Land'),
        ('commercial', 'Commercial'),
    ]

    STATUS_CHOICES = [
        ('for_sale', 'For Sale'),
        ('for_rent', 'For Rent'),
        ('sold', 'Sold'),
        ('rented', 'Rented'),
    ]

    agency = models.ForeignKey(Agency, on_delete=models.CASCADE, related_name='properties')
    title = models.CharField(max_length=300)
    image = models.ImageField(upload_to='properties/', blank=True, null=True)
    location = models.CharField(max_length=300, help_text="Street address")
    city = models.CharField(max_length=100)
    area = models.DecimalField(max_digits=10, decimal_places=2, help_text="Area in m²")
    rooms = models.PositiveIntegerField()
    floor = models.PositiveIntegerField()
    year_built = models.PositiveIntegerField()
    property_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    price = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        verbose_name_plural = "Properties"
        ordering = ['-id']

    def __str__(self):
        return self.title
