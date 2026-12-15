from django.db import models

# Create your models here.
class Booking(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    event_type = models.CharField(max_length=50)
    date = models.DateField()
    guests = models.IntegerField()
    message = models.TextField()

    def __str__(self):
        return self.name