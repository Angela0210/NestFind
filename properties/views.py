from django.shortcuts import render, get_object_or_404
from .models import Property


def index(request):
    properties = Property.objects.select_related('agency').all()
    return render(request, 'properties/index.html', {'properties': properties})


def details(request, id):
    property = get_object_or_404(Property.objects.select_related('agency'), id=id)
    return render(request, 'properties/details.html', {'property': property})
