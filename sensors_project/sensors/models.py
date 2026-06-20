from django.db import models

# Create your models here.
class Sensor(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class SensorData(models.Model):
    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE)
    temperature = models.FloatField()
    humidity = models.FloatField()
    aqi = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
   

    def __str__(self):
        return f"{self.sensor.name} - {self.temperature} - {self.humidity} - {self.aqi} - {self.timestamp}"