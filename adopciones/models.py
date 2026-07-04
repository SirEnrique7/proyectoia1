from django.db import models
from django.contrib.auth.models import User


class Animal(models.Model):
    SPECIES_CHOICES = [
        ('perro', 'Perro'),
        ('gato', 'Gato'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='animals')
    species = models.CharField(max_length=10, choices=SPECIES_CHOICES)
    name = models.CharField(max_length=100, blank=True)
    breed = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    age = models.CharField(max_length=50)
    size = models.CharField(max_length=50, blank=True)
    health_conditions = models.TextField(blank=True)
    care = models.TextField(blank=True)
    image = models.ImageField(upload_to='animals/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_species_display()} - {self.breed} ({self.owner.username})"

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('animal_detail', kwargs={'pk': self.pk})
