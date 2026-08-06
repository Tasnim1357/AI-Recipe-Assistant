from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.

User = get_user_model()


class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ingredient: {self.name}"
    



class GeneratedRecipe(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()

    instructions = models.TextField()
    nutrition_info = models.TextField(
        blank=True,
        null=True
    )

    health_benefits = models.TextField(
        blank=True,
        null=True
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Recipe: {self.title} by {self.user.user_name}"
    

class RecipeIngredient(models.Model):

    recipe = models.ForeignKey(
        GeneratedRecipe,
        on_delete=models.CASCADE,
        related_name="recipe_ingredients"
    )

    ingredient = models.ForeignKey(
        Ingredient,
        on_delete=models.CASCADE,
        related_name="ingredient_recipes"
    ) 

    quantity = models.CharField(max_length=100)


    def __str__(self):
        return f"{self.quantity} of {self.ingredient.name} for {self.recipe.title}"
  