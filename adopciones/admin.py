from django.contrib import admin
from .models import Animal


@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ('id', 'species', 'breed', 'owner', 'location', 'created_at')
    list_filter = ('species', 'location')
    search_fields = ('breed', 'owner__username', 'location')
