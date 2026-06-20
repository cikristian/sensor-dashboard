from django.shortcuts import render
from .models import Sensor

def sensor_list(request):
    sensors = Sensor.objects.all()
    return render(request, 'dashboard.html', {'sensors': sensors})