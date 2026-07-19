from django.contrib import admin
from .models import Ingredient, GeneratedRecipe

# Register your models here.

admin.site.register(Ingredient)
admin.site.register(GeneratedRecipe)